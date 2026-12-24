# Contract acceptance scenarios

Design expectations for future backend and frontend tests. These are not runtime test results.

| # | Scenario | Expected observable result |
|---|---|---|
| 1 | A Seller creates multiple stores. | 201 each time; same owner, distinct store IDs, no approval. |
| 2 | A Seller attempts to access another Seller's store. | 404 for an inaccessible store, including aggregate and write routes. |
| 3 | A Product has multiple attribute-based Variants. | Distinct variant IDs and SKUs represent each attribute combination. |
| 4 | A Product has only a Default Variant. | Create the default variant with an empty attribute map; reject zero variants. |
| 5 | A Customer maintains carts for multiple stores. | Listing returns both carts and editing one preserves the other. |
| 6 | A cart contains products from only one store. | Reject a variant from a different store and preserve the cart. |
| 7 | A Customer attempts checkout without authentication. | 401; create no order or hold. |
| 8 | A Variant price changes before checkout. | 409 price_confirmation_required; reload quote and explicitly confirm revised prices. |
| 9 | A Seller changes the price after Order creation. | Existing order snapshots and payOS amount remain unchanged. |
| 10 | Two Customers attempt to purchase the last available Variant concurrently. | Exactly one reservation succeeds and the other returns 409 insufficient_stock. |
| 11 | Multi-item inventory reservation fails partially and rolls back. | No order, partial hold or cart removal survives the failure. |
| 12 | QR payment creation succeeds and establishes the correct deadlines. | Only successful issuance sets display +9 minutes, payment +10 minutes and the grace deadline. |
| 13 | The QR disappears from the Frontend after nine minutes. | Hide QR and disable payment UI; keep server verification active. |
| 14 | A valid payment occurs between minutes nine and ten. | Verify and allocate the timely exact transfer; payment paid, order awaiting seller. |
| 15 | A QR payment attempt expires. | Mark attempt expired, emit expiry and keep unpaid order eligible. |
| 16 | Inventory remains reserved during the configured grace period. | Keep the same held quantities until reservationExpiresAt. |
| 17 | The reservation grace period expires without regeneration. | Release once; keep history and revalidate eligibility before another attempt. |
| 18 | QR regeneration succeeds while inventory remains reserved. | Reuse hold; create one successor with fresh deadlines. |
| 19 | QR regeneration succeeds after inventory reacquisition. | Reacquire all lines atomically before issuing a payable successor. |
| 20 | QR regeneration fails because inventory is unavailable. | 409 insufficient_stock; no new payable link. |
| 21 | QR regeneration fails due to a provider error. | Reconcile ambiguous provider outcome; do not extend prior hold indefinitely. |
| 22 | A duplicate PayOS webhook is received. | Acknowledge durable duplicate; no second allocation, stock commitment or email. |
| 23 | A valid webhook is delayed. | Use verified provider payment time; reconcile if eligibility or reservation has changed. |
| 24 | Payment arrives after expiration. | Record abnormal funds and preserve order state for seller investigation. |
| 25 | Payment arrives for an outdated payment attempt. | Record against original attempt; do not settle current attempt automatically. |
| 26 | Underpayment or overpayment occurs. | Record mismatch and preserve expected amount and unpaid allocation. |
| 27 | Payment confirmation races with cancellation. | Serialize transitions; settlement blocks cancellation, cancelled winner routes transfer to review. |
| 28 | Payment confirmation races with QR regeneration. | Only one outcome wins; never settle twice or publish overlapping live links. |
| 29 | A COD Order is created. | Atomically create pending order, pending COD payment, hold and confirmation deadline. |
| 30 | A Seller confirms a COD Order. | Confirm and commit held quantities once; payment stays pending. |
| 31 | An unconfirmed COD Order expires. | Cancel eligible pending COD, release once and notify. |
| 32 | A Seller records successful COD collection. | Owning seller records exact collection once; paid does not imply completed. |
| 33 | A COD delivery fails. | Record delivery_failed; uncollected COD fails and committed stock stays deducted. |
| 34 | A Seller confirms returned inventory. | Restore only confirmed resalable returned quantities, capped by original committed lines. |
| 35 | A Seller marks an Order as Delivered. | Set delivered and completionDueAt three days later; publish order.delivered. |
| 36 | A Customer confirms receipt. | Owned delivered and paid order completes; premature confirmation returns conflict. |
| 37 | An Order automatically completes after three days. | Worker completes eligible delivered paid order once, even if receipt confirmation races. |
| 38 | A Customer attempts to cancel a paid QR Order. | 409; direct customer to seller for exceptional resolution. |
| 39 | A Customer logs in from another device and invalidates the old session. | Second successful login replaces the prior session and leaves exactly one active session. |
| 40 | An invalidated session attempts a protected API request. | 401 session_invalidated even if the old access token has not expired. |
| 41 | An unauthorized user subscribes to a private STOMP destination. | Reject subscription and deliver no private payload. |
| 42 | A disconnected client reconnects and recovers authoritative state. | Reconnect, authenticate, subscribe and refresh authorized REST state; deduplicate by eventId. |
| 43 | A guest chatbot user attempts to access private Order information. | Reject private lookup; guest token grants only its public-information conversation. |
| 44 | AI responses pause during human support. | Suppress pending AI output; only the owning seller can reply during active handoff. |
| 45 | A user disables optional notification delivery but retains Notification Center history. | Persist inbox entry and unread state while suppressing optional delivery. |
| 46 | Dashboard revenue excludes unpaid and abnormal transactions. | Only allocated paid amounts contribute to recognized revenue. |
| 47 | A Seller attempts to export another store's report. | 404 for inaccessible store; no workbook, private rows or aggregate leaked. |

## Targeted contract scenarios

| Case | Input or transition | Expected result |
|---|---|---|
| 48 | Create or update a variant at 0 VND | Reject; preserve catalog. |
| 49 | Create a negative-price variant | Reject; create no variant. |
| 50 | Recomputed checkout total is zero | 422 invalid_cart; preserve cart and inventory. |
| 51 | Positive total outside verified channel eligibility | 422 payment_method_disabled for QR; COD remains independently eligible at checkout. |
| 52 | Authenticated registration probe without an attempt | Record only onboarding evidence; validate current revision only after matching registration success. |
| 53 | Probe has invalid signature | 401; no state change. |
| 54 | Repeat verified registration probe | Acknowledge once durably; no financial effects. |
| 55 | Verified unmatched financial callback during registration | Reconcile separately; never activate the channel from it. |
| 56 | First QR issuance succeeds | Active response includes order/payment/attempt/link IDs, active status, method, amount, VND, payload and three ordered deadlines. |
| 57 | QR regeneration succeeds | New active response with fresh display, payment and grace deadlines; preserve history. |
| 58 | Provider result incomplete or ambiguous | 503; withhold QR, reconcile before another create. |
| 59 | Effective expiry differs from required success-relative deadline | Withhold success; reconcile/cancel link and preserve bounded hold. |
| 60 | Initial hold expires without a successful attempt | Release once; initial issuance remains the recovery command for an eligible order. |
| 61 | All original stock available after release | Atomically reacquire, issue once, preserve snapshot. |
| 62 | One original variant unavailable | 409 insufficient_stock; no partial hold, payable link or cart insertion. |
| 63 | Retry ambiguous first creation | Lookup by original provider order code before retry; return established result or bounded recovery. |
| 64 | Two initial requests race after release | One reservation and at most one payable link across both requests. |
| 65 | Two lines share a variant; only one is returned | Restore only the identified orderItemId and record both order and line identity. |
| 66 | Replay a partial return | Same key/input replays without a second adjustment. |
| 67 | Cumulative return exceeds original line quantity | 409; roll back all lines. Duplicate identifiers in one request return 422. |
| 68 | Line belongs to another order | 422; no adjustment. Inaccessible target store/order returns 404. |
| 69 | order.completed carries confirmed | Reject event schema. |
| 70 | order.cancelled carries delivered | Reject event schema. |
| 71 | Guest AI times out before success | 503, no partial turn; retry same key. |
| 72 | Seller reply throttled | 429 with Retry-After; replay safely after delay. |
| 73 | Background generation/delivery fails after HTTP acceptance | Preserve accepted history; recover via history/events without another HTTP result or duplicate message. |
| 74 | Login replaces an existing session | Old REST, refresh and STOMP CONNECT fail. |
| 75 | Replaced session sends a protected frame | Deny SEND. |
| 76 | Replaced session tries to subscribe | Deny SUBSCRIBE. |
| 77 | Old subscription is idle during new private or store publication | Deliver nothing to the revoked session. |
| 78 | Logout followed by publication | Suppress subsequent authorized-only delivery, including on an already-open socket. |
| 79 | Reload an eligible pending QR order before first successful issuance, including after its hold is released. | GET returns issue; only createPayment can reserve or issue. |
| 80 | Reload before and after the active attempt's display deadline but before its payment deadline. | Both reads return reuse, identical attempt/link IDs, payload and original three deadlines; hide QR at the display deadline. Stock and clocks stay unchanged. |
| 81 | Reload after attempt expiry, with regeneration eligible or capped. | Return regenerate with expired attempt identity when eligible; otherwise none. Neither read reacquires inventory. |
| 82 | Reload during ambiguous provider creation or settlement. | Return poll without a usable link; continue reading until recovery resolves. |
| 83 | Reload after payment is paid, cancelled, failed or payment-level expired, or while COD is pending. | Return none and the actual method/status; offer no QR commands. |
