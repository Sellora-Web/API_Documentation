# Status updates

**Confirmed transport: WebSocket.** Real-time order, payment and notification updates use WebSocket as the primary transport. The documented HTTP reads remain available for initial page load, reconnect refresh and fallback polling when a WebSocket connection cannot be established.

**WebSocket contract.** Proposed connection at `/api/v1/shared/events` over WSS using a short-lived, authenticated session (Spring WebSocket with STOMP recommended; finalize framing protocol and JWT handshake flow with backend). Validate session and origin on connection and validate each subscription against the current principal. Customer payment subscriptions require order ownership. Inbox subscriptions are limited to the recipient. Revoke subscriptions on logout or access changes.

| Event | Proposed payload fields |
|---|---|
| payment.status.changed | eventId, occurredAt, paymentId, status |
| payment.qr.expired | eventId, occurredAt, paymentId, expiresAt |
| notification.created | eventId, occurredAt, notificationId, type |

IDs are strings, times are RFC 3339 timestamps, and status and type use the REST enums. Reconnect with backoff, authenticate again, reload current REST state and deduplicate by eventId.

**HTTP polling fallback.** Only used when WebSocket is unavailable or disconnected: read the customer payment resource every five seconds while pending (`qr`), stop at `expiresAt` or on `paid`, `failed`, `cancelled`, `expired` or `under_review`, and refresh once at expiry. While the inbox is visible without a live socket, refresh its first page every 30 seconds. Pause in background tabs, stop on logout and back off on transient failures.
