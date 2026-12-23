# Integration contracts for review

| Owner | Proposed inputs | Member 3 use |
|---|---|---|
| Member 1 | userId, active roles, verified email, store memberships, storeId, public policy and settings | Resolve principal, recipient and seller scope on each request. |
| Member 1 | storeId, productId, categoryId, published description, availability | Ground AI answers in visible products and current store policy. |
| Member 2 | orderId, customerId, storeId, sellerId, totalMinor, currency, orderStatus, payable flag | Check ownership and eligibility at payment creation and settlement. Single-store order rule applies: each cart and order belongs to one store only. |
| Member 2 | authorized order lines and same-store recommendations | Answer order and product questions within session scope. |

Proposed event envelope carries eventId, occurredAt, orderId and event type. Order events also carry order version and new status. Load trusted current details before delivery. Confirm event names, ordering and ownership with both members.

| Event | Internal consumer action |
|---|---|
| OrderCreated | Load verified customer address and order lines. Send order confirmation and notify the seller. |
| OrderStatusChanged / OrderCancelled | Resolve affected customer and seller, create inbox entries and apply preferences for status email. Stop issuing QR codes for cancelled orders. |
| PaymentConfirmed | Emit once per settled payment. Member 2 decides the order transition. Send customer payment confirmation and issue the invoice or receipt from trusted order and payment details. Receipt issuer and invoice rules are TBD. |
| DeliveryFailed | Retry transient failures with capped exponential backoff. Record permanent or exhausted failures for operator review. Deduplicate by event, recipient and message purpose. Retry limits are TBD. |

Verify callback signature using the chosen provider's specification. Persist verified event and transaction identifiers scoped by provider. Match reference, destination account, amount and currency against trusted payment data. Deduplicate both callback redelivery and different events reporting the same transfer. Commit settlement and its confirmation event once. Return 503 for temporary acceptance failure so the provider can retry.

QR expiry ends presentation at ten minutes and releases any stock reserved for that unpaid `qr` order. A verified late, mismatched, duplicate-value or cancelled-order transfer goes to reconciliation. Preserve evidence against the original reference, including superseded QR codes. An unmatched transfer stays in the reconciliation queue until identified. A matched payment can enter under_review. Review resolves it to paid or failed under a team-approved allocation/refund policy. Never reopen or fulfill a cancelled order automatically. Distinct extra transfers on an already-paid order require review while the original payment stays paid.

Cash on delivery (`cod`) payments start in `pending` status with no QR payload or 10-minute expiry, do not trigger payment webhooks, and reject QR replacement with `422`. A `cod` payment moves to `paid` once delivery cash collection is confirmed (or `failed`/`cancelled` if the order is cancelled or undelivered).

See [Member 3 integration interfaces](member-3-integrations.md) for email submission, human support and bidirectional Messenger and Zalo delivery.
