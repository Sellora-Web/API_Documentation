# Business decisions

| Classification | Decision |
|---|---|
| Confirmed | One layered Spring Boot backend, PostgreSQL, role-based logical interfaces, React/TypeScript/Vite, Vietnamese user-facing messages, VND, UTC instants and Asia/Ho_Chi_Minh reporting. |
| Confirmed | One primary role and one active session per account. Sellers own multiple stores without approval. Customers keep one cart per store. Verified email required before checkout. Seller delivers and collects cash. |
| Confirmed | Variant pricing and stock, exact public available quantities, Cloudinary images, payOS seller receipts of funds, shared Gmail OAuth sender, 90-day chat retention, STOMP 1.2, nine-minute QR display, ten-minute payment deadline, three-day completion. |
| MVP limits | Cart checkout only; no guest carts, shipping fees/providers, promotions, commissions, automatic refunds, regulated invoices or post-completion return/exchange management. |
| Future | Membership/employee management; Messenger and Zalo onboarding, unified external inbox and confirmed draft-order flows. |
| Configurable/TBD | Initial QR creation hold, reservation grace, maximum QR attempts, unpaid order lifetime and COD seller-confirmation timeout. Return actual applicable deadlines. Token lifetimes, idempotency retention, rate limits, mandatory notifications, exact receipt trigger and detailed administrative suspension policy require approval. |
| Provider dependent | Seller supplies credentials for an existing merchant channel. Seller self-service onboarding and sharing a credential configuration across stores are unconfirmed. Verify sandbox/live channel capability before rollout. |
| Unresolved | AI provider, capabilities beyond support/consultation, document formats/limits, deployment scale and service budget. Exceptional paid orders are resolved with the seller externally. |
| Technical recommendations | Conditional updates for stock and order revisions, transactional event intent and bounded workers inside the existing deployment. Verify behavior with implementation tests later. |

## Compatibility

Store-specific cart routes replace the singleton cart. Checkout requires cartId and acceptedPriceRevision; explicit item checkout is removed. Variant inputs replace authoritative product-level stock and price; use ordered image IDs and signed Cloudinary multipart fields. Preserve historical order snapshots during migration. Public product detail uses a narrower schema. Clients must handle delivered and delivery_failed, use the receipt operation for completion, and distinguish QR display, payment and reservation deadlines. Update provider adapters for the signed payOS body. Replace multiple concurrent token sessions with current-session validation. Migrate realtime consumers to the AsyncAPI event names and destinations. New reports and prefs add fields; clients handling enums must support revised states. The inventory and order mutations require expectedRevision. No implementation or configuration migration is performed by this specification.

Compatibility: new sellable prices and all checkout totals must be positive integer VND. Empty-cart totals, modifier deltas and aggregate revenue may be zero. QR success now requires attemptStatus, providerLinkId, qrPayload and all three deadlines. Merchant clients must handle submitted, verification_pending and disconnected alongside the existing states. Failed-delivery return lines now require orderItemId instead of variantId. Fixed-state order events reject inconsistent statuses. Replaced and logged-out sessions lose outbound event access immediately.
