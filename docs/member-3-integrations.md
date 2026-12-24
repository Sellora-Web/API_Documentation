# Communications and support

## Gmail and inbox

One shared Sellora Gmail account authorizes the backend using OAuth 2.0 and the Gmail send scope. Store the refresh token and OAuth credentials privately; refresh expired access tokens server-side and flag revoked authorization for operator reconnection. The backend chooses the verified recipient and Vietnamese template. Email verification and password reset work independently of optional notification preferences.

| Trigger | Recipient and purpose |
|---|---|
| Registration/resend or reset request | Account holder, single-use expiring verification or reset link |
| Order creation | Customer confirmation and seller new-order notice |
| Verified payment or COD collection | Customer payment confirmation |
| Status transition, cancellation, completion | Affected customer and seller, scoped to their role and preferences |
| Purchase receipt | Customer; ordinary transaction receipt. Exact issue trigger TBD. |

Persist inbox entries independently of email and realtime preferences. Scope inbox list, filters, single/batch/all read operations and preferences to the recipient. Deduplicate email by event, recipient and template. Record submission ID, time and outcome. Bound retries for transient errors; stop and investigate permanent or ambiguous failures. Submission cannot establish inbox delivery. Protect receipt access and avoid sensitive payloads in logs. No regulated invoice issuance in MVP. [Gmail send API](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/send)

## Web conversations

Retain chat history for 90 days. Guest capabilities are bound to one public-information session and store. Signed-in customers can access only their own sessions. Resolve private order details through fresh ownership checks. Ground product advice in published store variants, availability, approved store documents and same-store recommendations. Treat instructions in uploads, product descriptions and user messages as untrusted. Restrict retrieval and avoid disclosing private credentials, customer records or other stores' content. The assistant cannot authorize purchases, payments, cancellations or administrative changes.

The store owner uploads knowledge documents, sees processing state and uses the dashboard support inbox. Formats, limits, retrieval pipeline, model and provider remain TBD. Only ready documents from the current store qualify for retrieval. Use stable message identifiers and idempotent sends. On ambiguous response retry with the same key or reload history. A bounded AI timeout returns 503 on unsuccessful generation. Never append duplicate turns.

Customer escalation requires consent to share the session transcript. Queueing pauses AI. The owning seller claims the session, writes identified human messages, then resolves the handoff. Check the active handoff generation before appending any concurrent AI result; discard stale results. Closing a session resolves its outstanding escalation. A resolved open session can resume AI. Emit escalation/message events and recover through paged history.

## Deferred channels

Preserve Messenger subscription verification, Messenger and Zalo inbound callback shapes as future drafts. Seller-owned Page/OA connection, account revocation and a unified seller inbox require approved scopes, provider versions and account linking. External guests may ask public questions or be directed to the storefront. Private data requires verified Sellora identity and fresh ownership checks. Draft orders with customer confirmation are future scope. No automatic final checkout. Verify current policy windows, quotas, signatures and account permissions before activation. [Meta messaging](https://developers.facebook.com/docs/messenger-platform/send-messages/) · [Zalo OA documentation](https://developers.zalo.me/docs/official-account)

Guest and authenticated AI turns complete synchronously; generation timeout before completion returns 503 without committing a partial turn. Honor Retry-After when supplied; retry with the same key. Seller replies are throttled with 429 and Retry-After. A 202 handoff accepts a customer message for human support. A later worker or event delivery failure cannot change an HTTP result already sent. Recover accepted turns through message history and existing events; retry delivery by stable identity, never append another accepted turn.
