# Member 3 API inventory

## MVP contracts

23 operations. Shared inbox contracts serve both customer and seller. The callback is provider-facing.

| No. | Module | Role | HTTP Method | Endpoint | Description | Priority | Dependencies |
|---:|---|---|---|---|---|---|---|
| 1 | payment | customer | POST | `/api/v1/customer/payments` | Create an order payment (QR or COD) | MVP | M1 identity/store, M2 payable order |
| 2 | payment | customer | GET | `/api/v1/customer/payments/{paymentId}` | Read payment details and current status | MVP | M1 identity/store, M2 payable order |
| 3 | payment | customer | POST | `/api/v1/customer/payments/{paymentId}/qr-codes` | Issue a replacement QR | MVP | M1 identity/store, M2 payable order |
| 4 | payment | customer | GET | `/api/v1/customer/payment-transactions` | List customer payment transactions | MVP | M1 identity/store, M2 payable order |
| 5 | payment | seller | GET | `/api/v1/seller/payment-transactions` | List seller payment transactions | MVP | M1 identity/store, M2 payable order |
| 6 | payment | Provider | POST | `/api/v1/webhooks/payments` | Receive a bank transfer callback | MVP | Bank provider, M2 order reconciliation |
| 7 | notification | Customer and seller | GET | `/api/v1/shared/notifications` | List inbox notifications | MVP | M1 recipient identity, M2 order events |
| 8 | notification | Customer and seller | GET | `/api/v1/shared/notifications/unread-count` | Count unread notifications | MVP | M1 recipient identity, M2 order events |
| 9 | notification | Customer and seller | PUT | `/api/v1/shared/notifications/{notificationId}/read-state` | Mark one notification as read | MVP | M1 recipient identity, M2 order events |
| 10 | notification | Customer and seller | POST | `/api/v1/shared/notification-read-batches` | Mark selected notifications as read | MVP | M1 recipient identity, M2 order events |
| 11 | notification | Customer and seller | PUT | `/api/v1/shared/notifications/read-state` | Mark the entire inbox as read | MVP | M1 recipient identity, M2 order events |
| 12 | notification | Customer and seller | GET | `/api/v1/shared/notification-preferences` | Read notification preferences | MVP | M1 recipient identity, M2 order events |
| 13 | notification | Customer and seller | PUT | `/api/v1/shared/notification-preferences` | Replace notification preferences | MVP | M1 recipient identity, M2 order events |
| 14 | chatbot | customer | POST | `/api/v1/customer/chat-sessions` | Open a store-scoped chat session | MVP | M1 catalog and policies, M2 order context |
| 15 | chatbot | customer | GET | `/api/v1/customer/chat-sessions` | List chat sessions | MVP | M1 catalog and policies, M2 order context |
| 16 | chatbot | customer | PATCH | `/api/v1/customer/chat-sessions/{sessionId}` | Close a chat session | MVP | M1 catalog and policies, M2 order context |
| 17 | chatbot | customer | POST | `/api/v1/customer/chat-sessions/{sessionId}/messages` | Send a message to the AI or assigned support team | MVP | M1 catalog and policies, M2 order context |
| 18 | chatbot | customer | GET | `/api/v1/customer/chat-sessions/{sessionId}/messages` | Read chat history | MVP | M1 catalog and policies, M2 order context |
| 19 | chatbot | customer | POST | `/api/v1/customer/chat-sessions/{sessionId}/escalations` | Request human support with transcript consent | MVP | M1 identity, support desk |
| 20 | chatbot | customer | GET | `/api/v1/customer/chat-sessions/{sessionId}/escalations` | Read handoff status | MVP | M1 identity, support desk |
| 21 | messaging | Messenger | GET | `/api/v1/webhooks/messenger` | Verify callback subscription | MVP | Meta app and Page |
| 22 | messaging | Messenger | POST | `/api/v1/webhooks/messenger` | Receive signed Page messages | MVP | Meta Page, store mapping |
| 23 | messaging | Zalo | POST | `/api/v1/webhooks/zalo` | Receive signed Official Account text events | MVP | Zalo OA, store mapping |

## Internal workflows and outbound APIs

The 23 operations above are served by Sellora. The mail adapter, support desk and two provider send APIs are documented in [Member 3 integration interfaces](member-3-integrations.md). Order confirmation, payment confirmation, invoice/receipt delivery and seller/customer order status updates each have an explicit trigger and recipient. QR expiry and automatic verification use the payment lifecycle and [reconciliation rules](integration-contracts.md).
