# Status updates

Transport choice is TBD. The documented HTTP reads work independently of push delivery.

**Polling proposal.** Read the customer payment resource every five seconds while pending. Stop at expiresAt or on paid, failed, expired or under_review. At expiry refresh once for the latest state. Reconciliation may change the result later. Refresh on a subsequent visit or inbox notification. While the inbox is visible, refresh its first page every 30 seconds for order changes, including updates that leave the unread count unchanged. Pause in background tabs, stop on logout and back off on transient failures.

**WebSocket alternative (TBD).** Proposed connection at `/api/v1/shared/events` over WSS using a short-lived, authenticated same-origin session. Validate session and origin on connection and validate each subscription against the current principal. Customer payment subscriptions require order ownership. Inbox subscriptions are limited to the recipient. Revoke subscriptions on logout or access changes.

| Event | Proposed payload fields |
|---|---|
| payment.status.changed | eventId, occurredAt, paymentId, status |
| payment.qr.expired | eventId, occurredAt, paymentId, expiresAt |
| notification.created | eventId, occurredAt, notificationId, type |

IDs are strings, times are RFC 3339 timestamps, and status and type use the REST enums. Reconnect with backoff, authenticate again, reload current REST state and deduplicate by eventId. Delivery guarantees and browser authentication are TBD.
