# API conventions

Use plural resource names, kebab-case paths, camelCase JSON and unique verb-led operation IDs. Keep major version in /api/v1. Place cross-role recipient operations in shared. Bearer authentication and resource checks apply on every application request. Return 403 for disallowed roles and 404 for inaccessible records.

Use integer minor units (`amountMinor`) with `currency` from the order. For `VND` (0 decimal places), `150000` represents 150,000 VND — never multiply or divide by 100. Timestamps use RFC 3339. Lists default to page 0 and size 20, with maximum size 100. Return an empty items array for an empty page. Apply ownership before counting, filtering or selecting fields. IDs are opaque. Transaction field selection permits only the documented enum.

Error responses return `{ code, message }` and may include an optional `fieldErrors` array (`[{ field, message }]`) for field-level validation failures on `400` and `422` responses.

Payment creation and QR replacement require Idempotency-Key. Proposed retention is 24 hours per principal, method and target. Reserve keys atomically. Replay the original completed response for identical input, including its original expiry. Concurrent requests and changed payloads return 409. Order eligibility and single settlement remain enforced after key expiry.
