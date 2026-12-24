# Sellora API documentation

The [OpenAPI specification](openapi.yaml) indexes 111 HTTP operations across 86 paths. Four operations are deferred. See the [Member 1](docs/member-1-api-list.md), [Member 2](docs/member-2-api-list.md) and [Member 3](docs/member-3-api-list.md) API lists, [purchase lifecycle](docs/lifecycle.md), [STOMP contract](asyncapi.yaml), [decisions](docs/decisions.md), [acceptance scenarios](docs/acceptance.md) and [revision report](docs/revision-report.md).

## Review locally

Open this directory in VS Code and choose **Open with Live Server** on index.html. Alternatively, run `python -m http.server 8000 --bind 127.0.0.1` here and visit http://127.0.0.1:8000/. Swagger UI loads pinned assets from a CDN and needs internet access. Filter by tag or expand an operation to inspect its examples.

## Layout and collaboration

- openapi.yaml indexes role-specific Path Items under paths/.
- components/ contains domain schemas, examples, security, responses, parameters and request headers.
- docs/ contains the inventory, API guidelines, integration contracts, asynchronous alternatives and required email, support desk and channel interfaces.

Work on a feature branch per domain. Add a named Path Item in the role module, reference it from the root, and update the inventory in the same pull request. Give each method a unique operationId. Add reusable models in components/schemas and examples in components/examples. Resolve references relative to the containing file. Request review from the owning member for changes to dependencies. Validate with `openapi-spec-validator openapi.yaml` and inspect Swagger UI before merging. Use /api/v1, resource nouns and camelCase fields. Coordinate breaking changes under a new major URL version.

## Automated Gemini review

The Gemini reviewer runs when a PR to `main` opens, reopens or receives commits. It posts a report on the PR and a **Gemini Code Review** status on the reviewed head commit. Spectral validates the OpenAPI specification independently.

1. Install the workflow on the default branch. Under **Settings → Secrets and variables → Actions**, create the repository secret `GEMINI_API` with a key authorized for the Gemini API. Set the optional repository variable `GEMINI_MODEL` to override `gemini-3.1-flash-lite`. Choose a model supporting structured JSON output.
2. Enable Actions and allow the workflow token to read contents, post PR comments and write commit statuses. Use trusted contributors for same-repository branches. The workflow uses only base-branch scripts and treats GitHub diff text as data.
3. Run a same-repository PR against `main`. After the first status appears, open **Settings → Rules → Rulesets**, edit the ruleset targeting `main`, enable **Require status checks to pass**, and add **Gemini Code Review** from GitHub Actions alongside **Spectral Validation**. Retain the required human review. This workflow supports direct PR merges. Merge queues require additional integration.

Review covers correctness, readability, architecture, performance, concurrency, security, API contracts and tests. Confirmed HIGH or CRITICAL findings block the gate. Potential risks are reported separately through the confirmation field. Incomplete coverage, invalid model output, quota or API failures also fail the gate. Each report identifies the head commit. The reviewer can comment and report status. Developers own fixes, approvals and merges.

Only changed diff rows, surrounding hunk context, filenames and the base API conventions go to Google. The reviewer checks for sensitive paths, common credential formats, email addresses and exact workflow secret values. Pattern screening cannot identify every secret or confidential business detail. Enable this integration only for content approved for the configured Gemini service. Fork PRs receive a failing status and no Gemini request. To review one, a maintainer can inspect the changes and open a same-repository PR.

The budget is 80 files and 80 chunks per run, with roughly 12,000 serialized characters of diff per chunk. A missing or truncated patch, binary or metadata-only diff, oversized line or oversized report requires manual intervention. Split oversized PRs. Transient Gemini failures receive up to two retries. After correcting configuration or quota, rerun the workflow. The model sees diff context rather than every referenced file, so reviewers should inspect reported limitations.

For offline tests, install `jsonschema==4.25.1` in a Python 3.11+ environment and run `python -m unittest discover -s .github/scripts` from the repository root. Tests use mocked API responses.

## Hosting

For GitHub Pages, publish the contents of this directory at the root of the publishing branch, including .nojekyll. Select that branch and root in Settings > Pages. All specification paths are relative. To connect a future Render service, add its approved HTTPS origin to the root servers array. Paths already include /api/v1. Configure CORS on that service for the documentation origin. Enable selected Swagger UI submission methods only after team approval.
