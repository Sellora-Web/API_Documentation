# Dashboards and XLSX

Apply scope first: admin sees the platform, seller only the owned store, customer only their records. Use integer VND. Store instants in UTC, label reporting days in Asia/Ho_Chi_Minh. Use inclusive from and exclusive to, reject inverted ranges with 400, and enforce configured maximum synchronous range. Count an order or allocated payment once. Use stable ordering and deterministic identifier tie-breaks.

| Metric | Basis |
|---|---|
| Total users, stores and products; low stock | Scope snapshot at the end of the period. Low stock uses the configured variant threshold. |
| Total orders, GMV | Orders created in range. GMV is gross ordered value before settlement; show cancelled volume separately. No platform commission. |
| Orders by state, completed orders | Cohort created in range grouped by fulfillment state at the reporting cutoff. Completion refers to receipt or three-day completion with required payment. |
| Revenue and customer spending | Amount first allocated as paid during the period, including confirmed COD collection. Exclude unpaid orders, duplicate events, unmatched transfers and abnormal amounts until resolved. |
| Pending COD | Outstanding collectible COD amount at cutoff, excluding cancelled/failed collection. |
| Payment statistics | Count order-level payments by state at cutoff. Verified transactions and abnormal transfers are separate ledger records. |
| Best sellers | Rank units on allocated paid orders in range, then productId. |

Existing synchronous downloads return the XLSX media type with Content-Disposition attachment. Date filters use the same boundaries and scope as dashboards. Filename: sellora-{type}-{fromDate}-{toDate}.xlsx. Order sheets include orderId, storeId, createdAt, status, method, totalMinor, currency. Revenue sheets include allocation date, storeId, method, recognizedMinor, currency. Payment sheets include transactionId, orderId if matched, attemptId, disposition, amountMinor, recordedAt. Inventory sheets include productId, variantId, SKU, stockQuantity, reservedQuantity, availableQuantity. Admin store-performance sheets include storeId, order count, GMV, revenue and pending COD. Protect private fields and encode user-supplied cell text as text. Invalid filters return 400, invalid sessions 401, wrong roles 403, inaccessible stores 404 and throttled requests 429.
