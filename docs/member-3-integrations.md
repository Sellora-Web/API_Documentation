# Member 3 integration interfaces

## Transactional email

Member 3 consumes order and payment events and calls a private mail adapter. The following contract is a design proposal independent of the eventual mail provider.

| Trigger | Template | Trusted recipient and data |
|---|---|---|
| OrderCreated | order_confirmation | Order owner's verified email, order reference, line items and total from Member 2 |
| PaymentConfirmed | payment_confirmation | Paying customer's verified email, settled amount, currency and payment reference |
| PaymentConfirmed | receipt | Same customer, trusted invoice or receipt reference, amount and line items |
| OrderStatusChanged or OrderCancelled | order_status | Affected seller and customer, each with their own authorized view and email preference |

The worker submits one delivery per recipient and template. The adapter input contains deliveryId, eventId, template, verified recipient address, locale and template data loaded from the referenced order and payment. Receipt attachment or link must be scoped to the recipient. The adapter returns accepted with providerMessageId, transient_failure, or permanent_failure. Acceptance records submission. Delivery confirmation, if available from the selected provider, records final delivery separately. Use a stable deliveryId across retries. For ambiguous acceptance, query provider status or reconcile before resending. Never repeat a successful payment confirmation because a receipt delivery failed. Sender identity, provider API, retry limits and invoice issuer are team decisions.

## Human handoff

Customers request and read a handoff on their owned session. Share only that session's transcript after consent. The support desk receives escalationId, sessionId, storeId and a scoped transcript reference. The desk claims a queued ticket, producing assigned, then resolves it. Its authenticated adapter accepts updates containing eventId, escalationId, agentId, action and, for a reply, text. Check assignment and store access, deduplicate by eventId, append accepted agent replies to history, and forward channel replies through the originating account. Reject replies after resolution or session closure. Closing a session resolves its active ticket. After resolution an open session resumes AI responses. Staffing, desk vendor and retention are TBD.

## Messenger and Zalo

Register each channel's public HTTPS callback from the inventory with the corresponding provider. Messenger verifies its subscription with GET. Both channels deliver inbound text by signed POST. Configure the receiving Page or Official Account and permissions per store. Validate the configured app/account and the target of each message independently before accepting work. Bind conversations to channel, receiving account and sender. Never use a supplied customer ID as proof of identity. Unlinked users can ask about the store's published catalog and policies. Private order access requires a verified Member 1 account binding and a fresh ownership check against Member 2. The account-linking mechanism is TBD. Users can request human help in either channel. Obtain transcript consent before queuing the same handoff used by customer chat.

| External operation called by Member 3 | Request | Outcome |
|---|---|---|
| Messenger Send API, POST /{page-id}/messages on the approved Graph version | Use the receiving Page's token, recipient.id set to the sender's Page-scoped ID, messaging_type RESPONSE and message.text | Record the returned message_id against the outbound reply. |
| Zalo OA customer service API, POST /v3.0/oa/message/cs | Use the receiving OA's access_token header, recipient.user_id set to the OA-scoped sender ID, and message.text | Check the provider error code, then record data.message_id or the message identifier returned by the selected API revision. |

One accepted inbound message produces one conversation turn. Suppress echoes and deduplicate before invoking AI or the support desk. Persist a stable outbound reply ID. Retry transient delivery failures within the provider's messaging window and limits. Reconcile ambiguous sends before retrying. Record permanent failures for support review. Provider credentials stay server-side. Account provisioning, approved scopes and pinned provider versions must be confirmed before implementation.

Provider references: [Meta webhook setup](https://developers.facebook.com/docs/graph-api/webhooks/getting-started/), [Messenger Send API](https://developers.facebook.com/docs/messenger-platform/send-messages/), [Zalo OA documentation](https://developers.zalo.me/docs/official-account).
