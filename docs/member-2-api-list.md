# Member 2 API list

21 HTTP operations. See [integration responsibilities](integration-contracts.md) and [contract decisions](decisions.md).

| Method | Route | Operation | Purpose | Scope |
|---|---|---|---|---|
| GET | `/api/v1/public/stores/{storeId}/products/{productId}/recommendations` | `listProductRecommendations` | List cross-selling product recommendations within the same store | MVP |
| GET | `/api/v1/public/homepage` | `getHomepage` | Get aggregated homepage data | MVP |
| GET | `/api/v1/public/products` | `searchPublicProducts` | Search, filter and sort public products across stores | MVP |
| GET | `/api/v1/public/products/{productId}` | `getPublicProductById` | Read public product details by productId | MVP |
| POST | `/api/v1/customer/orders` | `createCustomerOrder` | Checkout and create a new single-store order | MVP |
| GET | `/api/v1/customer/orders` | `listCustomerOrders` | List authenticated customer order history | MVP |
| GET | `/api/v1/customer/orders/{orderId}` | `getCustomerOrder` | Read customer order details | MVP |
| POST | `/api/v1/customer/orders/{orderId}/cancel` | `cancelCustomerOrder` | Cancel a customer order | MVP |
| GET | `/api/v1/customer/dashboard` | `getCustomerDashboard` | Get customer personal order and spending statistics | MVP |
| GET | `/api/v1/seller/stores/{storeId}/orders` | `listSellerStoreOrders` | Page orders within the owned store, including existing orders during suspension | MVP |
| GET | `/api/v1/seller/stores/{storeId}/orders/{orderId}` | `getSellerStoreOrder` | Return snapshot and history only for an order in this owned store | MVP |
| PATCH | `/api/v1/seller/stores/{storeId}/orders/{orderId}/status` | `updateSellerOrderStatus` | Advance or cancel an order status (Seller) | MVP |
| GET | `/api/v1/customer/carts/{storeId}` | `getCustomerCart` | Read current customer single-store shopping cart | MVP |
| DELETE | `/api/v1/customer/carts/{storeId}` | `clearCustomerCart` | Clear the entire shopping cart | MVP |
| POST | `/api/v1/customer/carts/{storeId}/items` | `addCartItem` | Add a product with modifiers to the shopping cart | MVP |
| PATCH | `/api/v1/customer/carts/{storeId}/items/{itemId}` | `updateCartItem` | Update quantity, modifiers or note for a cart item | MVP |
| DELETE | `/api/v1/customer/carts/{storeId}/items/{itemId}` | `removeCartItem` | Remove an item from the shopping cart | MVP |
| GET | `/api/v1/customer/carts` | `listCustomerCarts` | List my store carts | MVP |
| POST | `/api/v1/customer/orders/{orderId}/receipt-confirmation` | `confirmOrderReceipt` | Confirm receipt of delivered order | MVP |
| POST | `/api/v1/seller/stores/{storeId}/orders/{orderId}/cash-collection` | `recordCodCollection` | Record successful COD cash collection | MVP |
| POST | `/api/v1/seller/stores/{storeId}/orders/{orderId}/returned-inventory` | `confirmReturnedInventory` | Confirm sellable returned quantities | MVP |
