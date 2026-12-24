# API conventions

Use plural resource names, kebab-case paths, camelCase JSON and unique verb-led operation IDs. Keep major version in /api/v1. Place cross-role recipient operations in shared. Bearer authentication and resource checks apply on every application request. Return 403 for disallowed roles and 404 for inaccessible records.

Use integer minor units (`amountMinor`) with `currency` from the order. For `VND` (0 decimal places), `150000` represents 150,000 VND — never multiply or divide by 100. Timestamps use RFC 3339. Lists default to page 0 and size 20, with maximum size 100. Return an empty items array for an empty page. Apply ownership before counting, filtering or selecting fields. IDs are opaque. Transaction field selection permits only the documented enum.

Error responses return `{ code, message }` and may include an optional `fieldErrors` array (`[{ field, message }]`) for field-level validation failures on `400` and `422` responses.

Each account has one primary role and one current server-side session identity. Atomically replace that identity on login, including concurrent logins. Validate the active identity and account status on every protected HTTP request and STOMP authentication/authorization. One refresh rotation wins per token; losing requests receive 401 and cannot invalidate the winning session. Logout and password reset invalidate the current access and refresh session. Email verification survives subsequent logins; require it before checkout. Session replacement and logout revoke refresh, protected REST, STOMP CONNECT, SUBSCRIBE, SEND and outbound private/store delivery on existing subscriptions immediately. Every reconnect requires the current session. Token lifetimes and detailed admin suspension policy remain open.

Idempotency keys scope to principal, method and target. Replay the original status/body for identical completed requests; distinguish in-flight or changed input with 409 idempotency_conflict. Require keys for checkout, payment issuance/regeneration, cash collection, client-driven critical order transitions and chat sends. Provider callbacks deduplicate by verified merchant/transfer identity. Retention TBD. Rate-limit authentication, recovery, chat, payment, upload and expensive exports; 429 carries Retry-After. Propagate X-Request-Id from critical requests to audit records and correlationId in events.

| HTTP | Stable error codes and client behavior |
|---|---|
| 400 | invalid_cart or malformed input; correct request. |
| 401 | authentication_failed, session_invalidated; obtain a valid session. |
| 403 / 404 | forbidden for wrong role or email_verification_required; resource_not_found for missing or inaccessible objects. |
| 409 | insufficient_stock, price_confirmation_required, store_unavailable, payment_attempt_expired, payment_already_settled, invalid_order_transition, concurrent_modification, idempotency_conflict. Refresh authoritative state before retry. |
| 422 | invalid_variant, payment_method_disabled, invalid_cart. Correct selection or cart. |
| 429 / 503 | rate_limit_exceeded or dependency_unavailable. Back off; reuse the original key on retry. |

Sort paged results by the selected key then stable resource ID. Projection and sorting accept explicit allowlists; permission filters apply before projection, counts and aggregation. Preserve additive compatibility where practical and announce removals. The specification revision records deliberate pre-implementation contract changes.

Password-reset and verification tokens are single-use, time-bounded and scoped to their purpose. Resend and forgot-password return the same accepted response for known and unknown email addresses. An expired or consumed token cannot change the account. A successful password reset invalidates both access and refresh credentials for the prior session; it does not verify an unrelated email. Treat sample expiresInSeconds values as examples. Session replacement takes effect on the next protected request even when its token signature and expiry remain valid.
