# Member 1 API inventory

## MVP contracts

49 operations covering authentication, email verification, user profiles, delivery addresses, presigned media uploads, public store/menu reads, admin-provisioned stores & staff assignments, seller store/hours/catalog/modifiers/inventory management, dashboards and XLSX exports.

| No. | Module | Role | HTTP Method | Endpoint | `operationId` | Description |
|---:|---|---|---|---|---|---|
| 1 | auth | Public | POST | `/api/v1/public/auth/register` | `registerUser` | Register a customer account |
| 2 | auth | Public | POST | `/api/v1/public/auth/login` | `loginUser` | Login with email and password |
| 3 | auth | Public | POST | `/api/v1/public/auth/refresh` | `refreshAccessToken` | Rotate refresh token and issue access token |
| 4 | auth | Shared | POST | `/api/v1/shared/auth/logout` | `logoutUser` | Revoke refresh token(s) |
| 5 | auth | Public | POST | `/api/v1/public/auth/verify-email` | `verifyEmail` | Confirm email ownership |
| 6 | auth | Public | POST | `/api/v1/public/auth/resend-verification` | `resendVerificationEmail` | Request new email verification link |
| 7 | auth | Public | POST | `/api/v1/public/auth/forgot-password` | `requestPasswordReset` | Request password reset email |
| 8 | auth | Public | POST | `/api/v1/public/auth/reset-password` | `resetPassword` | Reset password with single-use token |
| 9 | user | Shared | GET | `/api/v1/shared/profile` | `getMyProfile` | Read authenticated profile and memberships |
| 10 | user | Shared | PATCH | `/api/v1/shared/profile` | `updateMyProfile` | Update profile fields |
| 11 | user | Shared | PUT | `/api/v1/shared/profile/password` | `changeMyPassword` | Change password and revoke sessions |
| 12 | user | Shared | GET | `/api/v1/shared/addresses` | `listMyAddresses` | List saved delivery addresses |
| 13 | user | Shared | POST | `/api/v1/shared/addresses` | `createMyAddress` | Create a delivery address (lat/lng) |
| 14 | user | Shared | PATCH | `/api/v1/shared/addresses/{addressId}` | `updateMyAddress` | Update a delivery address |
| 15 | user | Shared | DELETE | `/api/v1/shared/addresses/{addressId}` | `deleteMyAddress` | Delete a delivery address |
| 16 | media | Shared | POST | `/api/v1/shared/media/presign` | `createMediaUploadUrl` | Create presigned object-storage upload URL |
| 17 | store | Public | GET | `/api/v1/public/stores` | `listPublicStores` | List active stores (Haversine radius filter) |
| 18 | store | Public | GET | `/api/v1/public/stores/{storeId}` | `getPublicStore` | Read public store profile and opening hours |
| 19 | catalog | Public | GET | `/api/v1/public/stores/{storeId}/categories` | `listPublicStoreCategories` | List active categories for a store |
| 20 | catalog | Public | GET | `/api/v1/public/stores/{storeId}/products` | `listPublicStoreProducts` | List visible products with modifiers |
| 21 | catalog | Public | GET | `/api/v1/public/stores/{storeId}/products/{productId}` | `getPublicProduct` | Read product detail and modifier options |
| 22 | store | Seller | GET | `/api/v1/seller/stores` | `listSellerStores` | List seller-assigned stores/branches |
| 23 | store | Seller | GET | `/api/v1/seller/stores/{storeId}` | `getSellerStore` | Read assigned store details |
| 24 | store | Seller | PATCH | `/api/v1/seller/stores/{storeId}` | `updateSellerStore` | Update store profile, radius, fees, closure |
| 25 | store | Seller | PUT | `/api/v1/seller/stores/{storeId}/opening-hours` | `replaceStoreOpeningHours` | Replace weekly opening hour slots |
| 26 | catalog | Seller | GET | `/api/v1/seller/stores/{storeId}/categories` | `listSellerCategories` | List store categories |
| 27 | catalog | Seller | POST | `/api/v1/seller/stores/{storeId}/categories` | `createCategory` | Create category |
| 28 | catalog | Seller | PATCH | `/api/v1/seller/stores/{storeId}/categories/{categoryId}` | `updateCategory` | Update category |
| 29 | catalog | Seller | DELETE | `/api/v1/seller/stores/{storeId}/categories/{categoryId}` | `deleteCategory` | Delete empty category |
| 30 | catalog | Seller | GET | `/api/v1/seller/stores/{storeId}/products` | `listSellerProducts` | List store products |
| 31 | catalog | Seller | POST | `/api/v1/seller/stores/{storeId}/products` | `createProduct` | Create product with optional modifiers |
| 32 | catalog | Seller | GET | `/api/v1/seller/stores/{storeId}/products/{productId}` | `getSellerProduct` | Read product for management |
| 33 | catalog | Seller | PATCH | `/api/v1/seller/stores/{storeId}/products/{productId}` | `updateProduct` | Update product metadata or pricing |
| 34 | catalog | Seller | DELETE | `/api/v1/seller/stores/{storeId}/products/{productId}` | `deleteProduct` | Archive (soft-delete) product |
| 35 | catalog | Seller | PUT | `/api/v1/seller/stores/{storeId}/products/{productId}/modifiers` | `replaceProductModifiers` | Replace Size/Topping/Sugar/Ice modifier groups |
| 36 | catalog | Seller | PATCH | `/api/v1/seller/stores/{storeId}/products/{productId}/inventory` | `updateProductInventory` | Adjust stock quantity with audit log |
| 37 | report | Seller | GET | `/api/v1/seller/stores/{storeId}/dashboard` | `getSellerDashboard` | Read store dashboard metrics |
| 38 | report | Seller | GET | `/api/v1/seller/stores/{storeId}/reports/export` | `exportSellerReport` | Export store report (.xlsx) |
| 39 | admin | Admin | POST | `/api/v1/admin/users` | `adminCreateUser` | Provision a staff, seller or admin account |
| 40 | admin | Admin | GET | `/api/v1/admin/users` | `adminListUsers` | List and filter users |
| 41 | admin | Admin | GET | `/api/v1/admin/users/{userId}` | `adminGetUser` | Read user details |
| 42 | admin | Admin | PATCH | `/api/v1/admin/users/{userId}/status` | `adminUpdateUserStatus` | Activate or suspend user account |
| 43 | admin | Admin | POST | `/api/v1/admin/stores` | `adminCreateStore` | Create a store/branch (active immediately) |
| 44 | admin | Admin | GET | `/api/v1/admin/stores` | `adminListStores` | List and filter all stores/branches |
| 45 | admin | Admin | GET | `/api/v1/admin/stores/{storeId}` | `adminGetStore` | Read store details |
| 46 | admin | Admin | PATCH | `/api/v1/admin/stores/{storeId}/status` | `adminUpdateStoreStatus` | Activate or suspend store/branch |
| 47 | admin | Admin | PUT | `/api/v1/admin/stores/{storeId}/members` | `adminAssignStoreMember` | Assign or update seller/staff store membership |
| 48 | report | Admin | GET | `/api/v1/admin/dashboard` | `getAdminDashboard` | Read platform-wide admin metrics |
| 49 | report | Admin | GET | `/api/v1/admin/reports/export` | `exportAdminReport` | Export platform report (.xlsx) |

## Internal contracts provided to Member 2 & Member 3

- `IdentityQueryService`: `userId`, `emailVerified`, `activeRoles`, `storeMemberships`, `status`, owned address coordinates.
- `StoreCatalogQueryService`: store snapshot (`isOpenNow`, radius, delivery fees, `deliveryMode`, `publicPolicy`) and visible product grounding for storefront and AI chatbot.
- `InventoryService`: atomic `reserveStock` / `releaseStock` / `commitStock` for 10-minute unpaid QR holds.
