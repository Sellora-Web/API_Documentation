# Cross-module integration contracts

[Order, payment and inventory transitions](lifecycle.md) govern all writers. Member 1 owns sessions, role, store ownership, published catalog and variant inventory. Member 2 owns carts, price acceptance, immutable order snapshots and fulfillment. Member 3 owns payment attempts, merchant credentials, allocation, transaction history, communications and chat. One layered Spring Boot application uses PostgreSQL. These boundaries are logical.

Member 2 calls the inventory boundary once for atomic all-line reservation, commit or release. Member 3 consumes trusted order totals and stock state, and coordinates conditional settlement with Member 2. Verify user/store ownership before retrieving data for statistics, AI, notifications or export. A suspended store accepts no new orders; its owner may finish existing ones.

Record actor, operation, resource, UTC time, correlation ID, before/after state or quantities, reason and outcome for admin account changes, suspension, store/payment configuration, catalog/variant changes, inventory, order transitions, cash collection, verification and abnormal transfers. Restrict audit access and redact credentials, authentication tokens, unnecessary personal data and banking details.

Persist notification intent together with the triggering transition. An internal worker deduplicates by event, recipient and purpose; retrying delivery must never repeat a financial action. See [communications](member-3-integrations.md), [real-time delivery](asynchronous-api.md) and [reporting rules](reporting.md).

## Cloudinary product images

The owning seller requests createMediaUploadUrl with purpose product_image, storeId, MIME type and declared size. The response supplies the upload URL, signed form fields, asset identifier and expiry. Upload the file directly using multipart POST. Keep the signing secret on the server. Validate actual format, size, store binding and upload result before attachment. Only JPEG, PNG and WebP are advertised by the image contract. The existing image size constraint is separate from the undecided knowledge-document policy.

Use replaceProductImages with the complete ordered list of authorized image IDs. A new ID replaces an image, moving an ID changes display order and omitting it detaches it. A failed ownership or asset check rejects the whole replacement. Product reads expose imageId, publicUrl and position. Detaching an asset must preserve historical order imagery where needed.
