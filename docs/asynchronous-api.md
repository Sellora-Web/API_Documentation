# STOMP over WebSocket

Use STOMP 1.2 at /api/v1/shared/events over WSS in deployment. The [AsyncAPI contract](../asyncapi.yaml) describes server sends. The transport uses STOMP frames inside WebSocket. No custom protocol binding is required.

CONNECT carries accept-version:1.2, negotiated heart-beat and Authorization: Bearer <access token> in STOMP headers. Verify origin, token, active session and account before CONNECTED. Reject invalid auth with ERROR and close. Authenticate each reconnect. Enforce current session and destination scope on SUBSCRIBE, SEND and outbound delivery, including passive subscriptions. From replacement login or logout onward, suppress all private and store events for the revoked session. Close the socket, invalidate its subscriptions or perform equivalent session-aware routing. Reconnect requires fresh authorization.

| Destination | Authorized subscriber | State recovery |
|---|---|---|
| /user/queue/payments | Authenticated payment owner | getPayment and customerTransactions |
| /user/queue/orders | Customer owning the order | listCustomerOrders, getCustomerOrder |
| /topic/stores/{storeId}/orders | Authenticated seller owning that store | listSellerStoreOrders, getSellerStoreOrder |
| /user/queue/notifications | Current recipient | listNotifications, getUnreadCount |
| /user/queue/chat | Authorized participant in the session or owning seller handling escalation | listMessages or listStoreSupportMessages |

Resolve private destinations from the principal. Authorize each SUBSCRIBE. Deny client SEND to notification destinations; all business commands use REST. Filter recipients before publication. Store events carry identifiers and state; payment credentials, addresses and transcript text must never be broadcast.

Negotiate heartbeats using client/server settings. Detect a missed negotiated heartbeat with transport tolerance. On disconnect reconnect with bounded exponential backoff and jitter, authenticate, resubscribe and refresh resources. Deduplicate eventId; ignore older revisions of the same resource. A revision gap triggers a REST refresh. Events indicate changes and REST supplies current state.

Without a live session, poll active QR payments every five seconds and refresh at both deadlines. Stop displaying at minute nine; continue checking settlement through minute ten. Refresh visible inbox every 30 seconds. Poll active order/chat detail with bounded backoff while visible, stop on terminal states or logout, pause in background and refresh on return. Guest chat uses its capability and REST history. No continuous inventory or dashboard broadcast.

Fixed order events carry their resulting state: created/pending, cancelled/cancelled, delivered/delivered and completed/completed. The generic update carries the transition state. Payment confirmation, failure and attempt expiry identify the transition by eventType; refresh getPayment for the current allocation and attempt.
