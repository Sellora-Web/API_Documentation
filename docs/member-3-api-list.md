# Member 3 API list

36 HTTP operations. See [integration responsibilities](integration-contracts.md) and [contract decisions](decisions.md).

| Method | Route | Operation | Purpose | Scope |
|---|---|---|---|---|
| POST | `/api/v1/customer/payments` | `createPayment` | Create an order payment (QR or COD) | MVP |
| GET | `/api/v1/customer/payments/{paymentId}` | `getPayment` | Read payment details and current status | MVP |
| POST | `/api/v1/customer/payments/{paymentId}/qr-codes` | `regenerateQr` | Issue a replacement QR | MVP |
| GET | `/api/v1/customer/payment-transactions` | `customerTransactions` | List customer payment transactions | MVP |
| GET | `/api/v1/seller/payment-transactions` | `sellerTransactions` | List seller payment transactions | MVP |
| POST | `/api/v1/webhooks/payments` | `receivePaymentEvent` | Receive a bank transfer callback | MVP |
| GET | `/api/v1/shared/notifications` | `listNotifications` | List inbox notifications | MVP |
| GET | `/api/v1/shared/notifications/unread-count` | `getUnreadCount` | Count unread notifications | MVP |
| PUT | `/api/v1/shared/notifications/{notificationId}/read-state` | `readNotification` | Mark one notification as read | MVP |
| POST | `/api/v1/shared/notification-read-batches` | `readBatch` | Mark selected notifications as read | MVP |
| PUT | `/api/v1/shared/notifications/read-state` | `readAll` | Mark the entire inbox as read | MVP |
| GET | `/api/v1/shared/notification-preferences` | `getPreferences` | Read notification preferences | MVP |
| PUT | `/api/v1/shared/notification-preferences` | `putPreferences` | Replace notification preferences | MVP |
| POST | `/api/v1/customer/chat-sessions` | `createSession` | Open a store-scoped chat session | MVP |
| GET | `/api/v1/customer/chat-sessions` | `listSessions` | List chat sessions | MVP |
| PATCH | `/api/v1/customer/chat-sessions/{sessionId}` | `closeSession` | Close a chat session | MVP |
| POST | `/api/v1/customer/chat-sessions/{sessionId}/messages` | `sendMessage` | Send a chat message | MVP |
| GET | `/api/v1/customer/chat-sessions/{sessionId}/messages` | `listMessages` | Read chat history | MVP |
| POST | `/api/v1/customer/chat-sessions/{sessionId}/escalations` | `requestEscalation` | Request human support | MVP |
| GET | `/api/v1/customer/chat-sessions/{sessionId}/escalations` | `getEscalation` | Read human support status | MVP |
| GET | `/api/v1/webhooks/messenger` | `verifyMessengerSubscription` | Verify the Messenger subscription | deferred |
| POST | `/api/v1/webhooks/messenger` | `receiveMessengerMessages` | Receive Messenger text messages | deferred |
| POST | `/api/v1/webhooks/zalo` | `receiveZaloMessages` | Receive Zalo text messages | deferred |
| GET | `/api/v1/seller/stores/{storeId}/payment-settings` | `getStorePaymentSettings` | Read safe connection status and enabled methods | MVP |
| PUT | `/api/v1/seller/stores/{storeId}/payment-settings` | `setStorePaymentMethods` | Set accepted payment methods | MVP |
| PUT | `/api/v1/seller/stores/{storeId}/payment-settings/payos` | `connectStorePayOS` | Connect or rotate payOS merchant credentials | MVP |
| DELETE | `/api/v1/seller/stores/{storeId}/payment-settings/payos` | `disconnectStorePayOS` | Disconnect payOS for new attempts | MVP |
| GET | `/api/v1/seller/stores/{storeId}/knowledge-documents` | `listKnowledgeDocuments` | List knowledge documents | MVP |
| POST | `/api/v1/seller/stores/{storeId}/knowledge-documents` | `uploadKnowledgeDocument` | Upload store knowledge document | MVP |
| GET | `/api/v1/seller/stores/{storeId}/support-sessions` | `listStoreEscalations` | List store escalations | MVP |
| GET | `/api/v1/seller/stores/{storeId}/support-sessions/{sessionId}/messages` | `listStoreSupportMessages` | List store support messages | MVP |
| POST | `/api/v1/seller/stores/{storeId}/support-sessions/{sessionId}/messages` | `sendSellerSupportReply` | Send seller support reply | MVP |
| PUT | `/api/v1/seller/stores/{storeId}/support-sessions/{sessionId}/status` | `setEscalationStatus` | Set escalation status | MVP |
| POST | `/api/v1/public/chat-sessions` | `createGuestChat` | Start public-information chat | MVP |
| POST | `/api/v1/public/chat-sessions/{sessionId}/messages` | `sendGuestMessage` | Send public chat message | MVP |
| GET | `/api/v1/public/chat-sessions/{sessionId}/messages` | `listGuestMessages` | Read guest chat history | MVP |
