"""Review GitHub-provided diff data using only trusted base-branch code."""
import json
import os
import re
import subprocess
import sys
import time
from collections import Counter
from functools import wraps
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from jsonschema import Draft202012Validator


LEVELS = ("CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO")
TEXT = {"type": "string"}
NUMBER = {"type": "integer", "minimum": 0}
STRINGS = {"type": "array", "items": TEXT}


def record(fields):
    return {"type": "object", "properties": fields, "required": list(fields),
            "additionalProperties": False}


FINDING = record({
    "file": TEXT, "lineStart": NUMBER, "lineEnd": NUMBER, "category": TEXT,
    "severity": {"type": "string", "enum": list(LEVELS)}, "description": TEXT,
    "impact": TEXT, "solution": TEXT, "suggestion": TEXT,
    "confidence": {"type": "string", "enum": ["low", "medium", "high"]},
    "confirmed": {"type": "boolean"},
})
SCHEMA = record({
    "status": {"type": "string", "enum": ["PASS", "FAIL"]}, "summary": TEXT,
    "counts": record(dict.fromkeys(LEVELS, NUMBER)),
    "findings": {"type": "array", "items": FINDING},
    "limitations": STRINGS, "unreviewed": STRINGS,
})
SENSITIVE = re.compile(
    r"(?P<private_key>-----BEGIN [\w ]*PRIVATE KEY)"
    r"|(?P<provider_key>(?:gh[pousr]_|github_pat_|AIza|sk_live_|AKIA)[A-Za-z0-9_/-]{12,})"
    r"|(?P<credential_assignment>(?:password|passwd|api[_-]?key|secret|token)\s*['\"]?\s*[:=]\s*['\"][^\s'\"$]{6,})"
    r"|(?P<bearer>Bearer\s+[A-Za-z0-9._~-]{16,})|(?P<email>[\w.+-]+@[\w.-]+\.[a-z]{2,})", re.I)
RESTRICTED = re.compile(r"(?:^|/)(?:\.env(?:\..*)?|credentials(?:\..*)?|id_rsa|id_ed25519)$"
                        r"|\.(?:pem|key|p12|pfx|keystore)$", re.I)


class ReviewError(Exception):
    """Only use safe, fixed messages in public reports."""


def stage(label):
    def decorate(function):
        @wraps(function)
        def run(*args, **kwargs):
            try:
                return function(*args, **kwargs)
            except Exception as error:
                if not getattr(error, "_review_logged", False):
                    detail = str(error) if isinstance(error, ReviewError) else "Operation failed."
                    cause = error.__cause__ or error
                    print(f"Stage={label} exception={type(cause).__name__}: {detail}", file=sys.stderr)
                    error._review_logged = True
                raise
        return run
    return decorate


@stage("sensitive-material screening")
def screen(value, *, diff=False, source="review input"):
    # A complete YAML scheme declaration names an authentication scheme. Its
    # final word is not the start of a credential on the following diff line.
    scan_text = re.sub(r"(?im)^([ +\-][ \t]*scheme:[ \t]+)bearer(?=[ \t]*\r?\n[+-][A-Za-z_][\w.-]*:[ \t]*\r?$)",
                       r"\1", value) if diff else value
    match = SENSITIVE.search(scan_text)
    if any(secret and secret in value for secret in
           (os.getenv("GEMINI_API_KEY"), os.getenv("GH_TOKEN"))):
        rule = "configured_secret"
    elif match:
        rule = match.lastgroup
    else:
        return
    raise ReviewError(f"Sensitive material detected ({source}, rule={rule}). Review coverage is incomplete.")


def gate(findings, incomplete):
    return "FAIL" if incomplete or any(
        f["confirmed"] and f["severity"] in ("CRITICAL", "HIGH") for f in findings
    ) else "PASS"


@stage("Gemini response validation")
def parse(envelope, filename, lines):
    candidate, = envelope["candidates"]
    if candidate["finishReason"] != "STOP":
        raise ReviewError("Gemini did not finish the review.")
    raw = "".join(p["text"] for p in candidate["content"]["parts"] if not p.get("thought"))
    result = json.loads(raw)
    if not Draft202012Validator(SCHEMA).is_valid(result):
        raise ReviewError("Gemini returned a response outside the review schema.")
    screen(json.dumps(result, ensure_ascii=False))
    counts = Counter(f["severity"] for f in result["findings"])
    for f in result["findings"]:
        start, end = f["lineStart"], f["lineEnd"]
        if f["file"] != filename or (start, end) != (0, 0) and (
                start not in lines or end not in lines or end < start):
            raise ReviewError("A finding referenced a location outside its review chunk.")
    if any(result["counts"][s] != counts[s] for s in LEVELS) or (
            result["status"] != gate(result["findings"], result["unreviewed"])):
        raise ReviewError("Gemini returned inconsistent counts or status.")
    return result


def chunks(file, file_number=1):
    name = file["filename"]
    if RESTRICTED.search(name) or RESTRICTED.search(file.get("previous_filename", "")):
        raise ReviewError("A sensitive file requires manual review.")
    patch = file.get("patch", "")
    screen(name, source=f"PR file {file_number} name")
    screen(patch, diff=True, source=f"PR file {file_number} patch")
    rows, size, old, new = [], 0, None, None
    added = removed = 0
    for line in patch.split("\n"):
        header = re.fullmatch(r"@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@.*", line)
        if header:
            old, new = map(int, header.groups())
            continue
        if line in ("", "\\ No newline at end of file"):
            continue
        if old is None or line[0] not in "+- ":
            raise ReviewError("Unsupported diff format.")
        add, delete = line.startswith("+"), line.startswith("-")
        row = [None if add else old, None if delete else new, line]
        length = len(json.dumps(row))
        if length > 12000:
            raise ReviewError("A diff line exceeds the review budget.")
        if size + length > 12000:
            yield rows
            rows, size = [], 0
        rows.append(row)
        size += length
        old += not add
        new += not delete
        added += add
        removed += delete
    if not rows or (added, removed) != (file["additions"], file["deletions"]):
        raise ReviewError("A file has a missing, binary or truncated diff.")
    yield rows


def provider_reason(error):
    # Provider prose may echo request data. Translate only known status codes.
    reasons = {"INVALID_ARGUMENT": "Invalid request.", "UNAUTHENTICATED": "Authentication failed.",
               "PERMISSION_DENIED": "Permission denied.", "NOT_FOUND": "Resource unavailable.",
               "RESOURCE_EXHAUSTED": "Quota or rate limit reached.", "UNAVAILABLE": "Service unavailable.",
               "INTERNAL": "Internal provider error.", "DEADLINE_EXCEEDED": "Provider timeout."}
    try:
        status = json.loads(error.read(8192))["error"]["status"]
        return reasons.get(status, "Unclassified provider error.")
    except (ValueError, TypeError, KeyError, OSError):
        return "Provider details unavailable."


@stage("Gemini request")
def generate(prompt, data):
    model = os.environ["GEMINI_MODEL"]
    if not re.fullmatch(r"gemini-[a-z0-9.-]+", model) or not os.environ.get("GEMINI_API_KEY"):
        raise ReviewError("Check the Gemini model and secret configuration.")
    body = {"systemInstruction": {"parts": [{"text": prompt}]},
            "contents": [{"role": "user", "parts": [{"text": json.dumps(data)}]}],
            "generationConfig": {"responseMimeType": "application/json",
                                 "responseJsonSchema": SCHEMA, "maxOutputTokens": 8192}}
    request = Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                      data=json.dumps(body).encode(), headers={"Content-Type": "application/json",
                      "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=60) as response:
                return json.load(response)
        except HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise ReviewError(f"HTTP {error.code}. {provider_reason(error)}") from error
        except (TimeoutError, URLError) as error:
            if attempt == 2:
                raise ReviewError("Gemini request timed out or could not connect.") from error
        time.sleep(2 ** (attempt + 1))


@stage("GitHub API")
def gh(endpoint, payload=None):
    args = ["gh", "api", f"repos/{os.environ['GITHUB_REPOSITORY']}/{endpoint}"]
    if payload is not None:
        args += ["--input", "-", "--silent"]
    output = subprocess.run(args, input=json.dumps(payload) if payload else None,
                            capture_output=True, text=True, encoding="utf-8", timeout=45)
    if output.returncode:
        match = re.search(r"\bHTTP ([1-5][0-9]{2})\b", output.stderr)
        detail = f"HTTP {match[1]}" if match else "HTTP status unavailable"
        raise ReviewError(f"GitHub API request failed ({detail}).")
    return json.loads(output.stdout) if output.stdout else None


@stage("review preparation and aggregation")
def review(pr):
    endpoint = f"pulls/{pr['number']}"
    current = gh(endpoint)
    if any(current[side]["sha"] != pr[side]["sha"] for side in ("base", "head")):
        raise ReviewError("The pull request changed. A fresh review is required.")
    total = current["changed_files"]
    if not 0 < total <= 80:
        raise ReviewError("The pull request exceeds the file budget or has no diff.")
    files = gh(f"{endpoint}/files?per_page=100")
    if len(files) != total:
        raise ReviewError("GitHub returned an incomplete file list.")
    prompt = Path(".github/prompts/code-review.md").read_text(encoding="utf-8")
    guidelines = Path("docs/api-guidelines.md").read_text(encoding="utf-8")
    screen(guidelines)
    work = []
    for file_number, file in enumerate(files, start=1):
        for rows in chunks(file, file_number):
            work.append((file["filename"], rows))
            if len(work) > 80:
                raise ReviewError("The diff exceeds the 80-request budget.")
    findings, notes, missing, summaries = {}, set(), set(), []
    for name, rows in work:
        data = {"file": name, "rows": rows, "baseGuidelines": guidelines}
        result = parse(generate(prompt, data), name, {r[1] for r in rows if r[1]})
        summaries.append(result["summary"])
        notes.update(result["limitations"])
        missing.update(result["unreviewed"])
        for f in result["findings"]:
            key = (name, f["lineStart"], f["lineEnd"], f["description"].casefold().strip())
            previous = findings.get(key)
            priority = lambda item: (item["confirmed"], -LEVELS.index(item["severity"]))
            if previous is None or priority(f) > priority(previous):
                findings[key] = f
    current = gh(endpoint)
    if any(current[side]["sha"] != pr[side]["sha"] for side in ("base", "head")):
        raise ReviewError("The pull request changed during review.")
    status = gate(findings.values(), missing)
    report = {"status": status, "files": total, "chunks": len(work),
              "summary": list(dict.fromkeys(summaries)),
              "counts": {s: sum(f["severity"] == s for f in findings.values()) for s in LEVELS},
              "findings": list(findings.values()), "limitations": sorted(notes),
              "unreviewed": sorted(missing)}
    return status, json.dumps(report, indent=2, ensure_ascii=False)


def main():
    pr = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())["pull_request"]
    try:
        if pr["head"]["repo"]["full_name"] != os.environ["GITHUB_REPOSITORY"]:
            raise ReviewError("Fork review requires a maintainer-reviewed same-repository branch.")
        status, report = review(pr)
    except ReviewError as error:
        status, report = "FAIL", str(error)
        if not getattr(error, "_review_logged", False):
            print(f"Stage=PR eligibility exception=ReviewError: {error}", file=sys.stderr)
    except Exception:
        status, report = "FAIL", "Review incomplete. Invalid API response or runner error."
    # Indented plain text neutralizes Markdown, mentions, images and HTML from the model.
    body = f"Gemini Code Review **{status}** for \x60{pr['head']['sha']}\x60\n\n"
    body += "\n".join("    " + line for line in report.splitlines())
    if len(body.encode()) > 60000:
        status = "FAIL"
        body = "Gemini Code Review **FAIL**. Report exceeds the comment limit. Split the PR."
    try:
        gh(f"issues/{pr['number']}/comments", {"body": body})
    except Exception:
        return 1  # gh already logged a sanitized diagnostic.
    if status != "PASS":
        print("Review gate returned FAIL; see the PR comment.", file=sys.stderr)
    return int(status != "PASS")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:
        print(f"Stage=review runner exception={type(error).__name__}", file=sys.stderr)
        sys.exit(1)
