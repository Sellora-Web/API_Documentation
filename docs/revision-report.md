# API contract revision 0.5.0

## Change summary and requirements traceability

The HTTP index contains 111 operations across 86 paths, including 107 MVP operations and four deferred operations. The previous index contained 89 operations. Use the [Member 1](member-1-api-list.md), [Member 2](member-2-api-list.md) and [Member 3](member-3-api-list.md) tables for exact methods, routes, operation IDs and release status.

| Owner | Requirement | Contract or internal responsibility | Coverage and limit |
|---|---|---|---|
| M1 | Signup, login, logout, forgot/reset password, verification and profile | Public auth operations, logoutUser, getMyProfile, updateMyProfile, changeMyPassword; current-session rules in api-guidelines.md | MVP. Token expiry and suspension policy configurable. |
| M1 | Role-based access, user and store administration | Admin user/status and store/status APIs; single role; seller store ownership | MVP. Membership endpoint retained as deferred. |
| M1 | Store creation, settings, categories and catalog | createSellerStore, seller store/settings/hours and category/product CRUD | MVP. Suspension preserves existing fulfillment. |
| M1 | Variant selection model, images and inventory | createProductVariant, updateProductVariant, replaceProductImages, createMediaUploadUrl, updateProductInventory, listVariantAdjustments | MVP. Variant is the stock and price authority; product images reference seller-scoped Cloudinary uploads. |
| M1 | Statistics, XLSX and administrative/inventory audit | Admin/seller dashboards and exports; transactional audit responsibility in integration-contracts.md | MVP. Bounded synchronous reports; no public audit management. |
| M2 | Homepage, storefront, search, filter/sort, details, variant selection and same-store recommendations | Public homepage, store, product, category, search and recommendation reads; PublicProduct/PublicVariant | MVP. Summary values derive from visible variants. |
| M2 | Multiple store carts, add/edit/remove/clear, notes | listCustomerCarts, getCustomerCart, addCartItem, updateCartItem, removeCartItem, clearCustomerCart | MVP. One persistent cart per customer/store. Explicit clear scoped to one store. |
| M2 | Cart checkout, accepted price and immutable order creation | createCustomerOrder, Cart.priceRevision, CreateOrderRequest, OrderItem | MVP. Retry with an idempotency key; failed checkout preserves cart and rolls back holds. |
| M2 | Customer/seller order management, status, cancellation, order history/detail | Customer and seller order list/detail, cancelCustomerOrder, updateSellerOrderStatus | MVP. See lifecycle table for exact stock, payment and authorization effects. |
| M2 | Delivery, customer receipt and completion | confirmOrderReceipt, seller delivered transition and internal three-day job | MVP. Completion also requires paid state. |
| M2 | Customer statistics | getCustomerDashboard and reporting.md | MVP. Owned records only. |
| M3 | Merchant setup, enabled methods and connection status | getStorePaymentSettings, setStorePaymentMethods, connectStorePayOS, disconnectStorePayOS | MVP contract. No provider OAuth assumption; provisioning and credential reuse unresolved. |
| M3 | QR initiation, expiry, regeneration and payment state | createPayment, regenerateQr, getPayment, QrAttempt and three distinct deadlines | MVP. Grace, retry cap and unpaid lifetime configurable. |
| M2/M3 | COD payment, collection, failed delivery and sellable returns | Pending payment on checkout; recordCodCollection and confirmReturnedInventory | MVP. Unconfirmed COD timeout configurable. |
| M3 | Automatic verification, history, webhook, reconciliation and abnormal funds | receivePaymentEvent, customerTransactions, sellerTransactions; internal lookup, matching and audit | MVP. Seller resolves exceptional funds externally. No automated refunds. |
| M3 | Gmail OAuth, confirmation, receipt and status emails | Internal Gmail adapter and event/recipient table in member-3-integrations.md | MVP. Receipt issue trigger and mandatory notification policy TBD. |
| M3 | Persistent notification center, read state and preferences | Recipient inbox and preference APIs, notification.created | MVP. Optional delivery preferences do not erase inbox entries. |
| M3 | AI support, consultation, private history and public guest chat | Customer sessions/messages; createGuestChat, sendGuestMessage, listGuestMessages | MVP contract. AI provider and additional capability set TBD. |
| M3 | Seller knowledge uploads and processing state | uploadKnowledgeDocument and listKnowledgeDocuments | MVP contract. Formats, limits and pipeline TBD. |
| M3 | Human escalation and seller interface | Customer escalation; listStoreEscalations, listStoreSupportMessages, setEscalationStatus and sendSellerSupportReply | MVP. Consent, store isolation, exclusive AI/human response and 90-day retention. |
| M3 | Facebook Messenger and Zalo | Existing three channel callbacks and future account-linking requirements | Deferred. Provider permissions, messaging policies and account linking require verification before activation. |

The 22 added operations cover seller store creation (1), variant administration/history and ordered images (4), multi-cart discovery (1), delivery/collection/return confirmation (3), merchant settings (4), seller knowledge/support (6), and guest chat (3). Each exposes an actor action or a client read. Scheduled expiry, stock commitment, automatic completion, mail, retries and reconciliation stay internal.

The five singleton-cart operations moved to store-addressed resources, and inventory adjustment moved to the variant path. Their operation IDs were preserved. The membership operation and three external channel operations remain indexed with x-release-stage: deferred. The provider callback retains its URL but changes its wire format. The authoritative source for every current operation is openapi.yaml.

OpenAPI changes include variant/public variant, image, adjustment history, public store/product, QR attempt, payment settings, seller knowledge document and report schemas. Cart, order snapshot, user roles, stock adjustment, payment, transaction projection, upload authorization, checkout, errors and preferences were revised. AsyncAPI describes payment confirmation/expiry/failure, order creation/update/cancellation/delivery/completion, notification creation, AI replies, seller replies and escalation changes.

## Audit resolution

| Finding | Status | Correction and evidence | Remaining limitation |
|---|---|---|---|
| F01 QR and stock deadlines | Resolved | lifecycle.md, payment.yaml, order.yaml distinguish initial hold, +9 display, +10 settlement and grace. | Policy durations TBD. |
| F02 Provider callback mismatch | Resolved at contract level | paths/webhooks/payments.yaml accepts payOS signed data envelope. | Merchant interoperability needs provider testing. |
| F03 Order/payment method authority | Resolved | Customer order and payment contracts derive the method/amount from the order and create COD identity at checkout. | Runtime transaction tests pending. |
| F04 Fulfillment and COD | Resolved | Seller order status, cash collection, return confirmation and customer receipt operations. | COD timeout TBD. |
| F05 Concurrent settlement and cancellation | Resolved at contract level | lifecycle.md specifies eligibility, serialized outcomes, deduplication and abnormal records. | Database concurrency is untested. |
| F06 Realtime protocol | Resolved | asyncapi.yaml and asynchronous-api.md define messages, destinations, auth, recovery and heartbeats. | Deployment-specific heartbeat settings. |
| F07 Identity and resource authorization | Partially resolved | api-guidelines.md and auth/store paths require one active session and seller ownership. | Passive delivery after replacement or logout is forbidden. Detailed administrative suspension policy remains open. |
| F08 Public catalog projection | Resolved | catalog.yaml, store.yaml and public paths separate public fields from seller inventory. | Test serialization in the implementation. |
| F09 Ambiguous checkout | Resolved | order.yaml and customer checkout require cartId and acceptedPriceRevision. | Direct checkout deliberately excluded. |
| F10 Stale edits | Resolved at contract level | Inventory/order writes use expectedRevision and 409. | Verify concurrent behavior later. |
| F11 Reporting definitions | Resolved at contract level | reporting.md, dashboard schemas and export operations define scopes, dates, revenue and columns. | Operational maximum range configurable. |
| F12 Email and receipts | Partially resolved | member-3-integrations.md selects shared Gmail OAuth and ordinary receipts. | Exact receipt trigger and mandatory notification policy open. |
| F13 AI and channels | Partially resolved | Customer/guest chat, seller support and knowledge operations, integration and STOMP docs. | AI implementation decisions TBD; external channels deferred. |
| F14 Rate limits and recovery | Resolved at contract level | api-guidelines.md, shared 429 and critical operation request IDs. | Production limits TBD. |
| F15 Stale inventory / lint configuration | Partially resolved | README and three member indexes count actual operations. | Spectral configuration and CI pinning outside authorized scope. |
| F16 Gemini gate availability | Outside authorized scope | Existing reviewer and workflow configuration were preserved. | Fork handling, outages and required-check policy remain repository decisions. |

## Compatibility and readiness

See [compatibility and decision log](decisions.md) for breaking wire changes, client migration, deferred scope and configurable policy. The future backend must enforce session revocation, variant stock transactions, provider verification, deadlines, access boundaries and event delivery. The future frontend must select store and variant, accept revised prices, use separate QR clocks, support new order transitions, and recover realtime state from REST.

The contracts support parallel work on the three members’ MVP interfaces. Production payment activation still needs a real merchant-channel integration check. Production policy values, receipt triggering and knowledge-file acceptance require team approval. The 78 [acceptance scenarios](acceptance.md) are specifications for future tests.

## Validation

OpenAPI 3.1 validation passed using python -m openapi_spec_validator openapi.yaml. Spectral lint openapi.yaml --fail-severity=error passed after quoting numeric-looking phone examples. A separate resolved-document check verified 111 unique operation IDs, path parameters, referenced security schemes and 500 media example occurrences against their resolved schemas. The AsyncAPI document passed the installed official 3.0.0 JSON Schema and local-reference checks. The existing five mocked Gemini reviewer tests passed. Git diff whitespace validation passed. These checks do not execute Spring Boot, React, PostgreSQL, Cloudinary, Gmail or payOS.
