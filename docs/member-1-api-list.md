# Member 1 API list

54 HTTP operations. See [integration responsibilities](integration-contracts.md) and [contract decisions](decisions.md).

| Method | Route | Operation | Purpose | Scope |
|---|---|---|---|---|
| POST | `/api/v1/public/auth/register` | `registerUser` | Register a new customer account | MVP |
| POST | `/api/v1/public/auth/login` | `loginUser` | Authenticate with email and password | MVP |
| POST | `/api/v1/public/auth/refresh` | `refreshAccessToken` | Rotate refresh token and issue a new access token | MVP |
| POST | `/api/v1/public/auth/verify-email` | `verifyEmail` | Confirm email ownership with verification token | MVP |
| POST | `/api/v1/public/auth/resend-verification` | `resendVerificationEmail` | Request a new email verification link | MVP |
| POST | `/api/v1/public/auth/forgot-password` | `requestPasswordReset` | Request a password reset email | MVP |
| POST | `/api/v1/public/auth/reset-password` | `resetPassword` | Reset password using a single-use token | MVP |
| POST | `/api/v1/shared/auth/logout` | `logoutUser` | Revoke refresh token(s) and sign out | MVP |
| GET | `/api/v1/shared/profile` | `getMyProfile` | Read the authenticated user's profile | MVP |
| PATCH | `/api/v1/shared/profile` | `updateMyProfile` | Update the authenticated user's profile | MVP |
| PUT | `/api/v1/shared/profile/password` | `changeMyPassword` | Change password for the authenticated user | MVP |
| GET | `/api/v1/shared/addresses` | `listMyAddresses` | List saved delivery addresses | MVP |
| POST | `/api/v1/shared/addresses` | `createMyAddress` | Save a new delivery address | MVP |
| PATCH | `/api/v1/shared/addresses/{addressId}` | `updateMyAddress` | Update a saved delivery address | MVP |
| DELETE | `/api/v1/shared/addresses/{addressId}` | `deleteMyAddress` | Delete a saved delivery address | MVP |
| POST | `/api/v1/shared/media/presign` | `createMediaUploadUrl` | Request a presigned object-storage upload URL | MVP |
| GET | `/api/v1/public/stores` | `listPublicStores` | List active stores (optionally filtered by delivery radius) | MVP |
| GET | `/api/v1/public/stores/{storeId}` | `getPublicStore` | Read public store profile, policies and opening hours | MVP |
| GET | `/api/v1/public/stores/{storeId}/categories` | `listPublicStoreCategories` | List active categories for a store | MVP |
| GET | `/api/v1/public/stores/{storeId}/products` | `listPublicStoreProducts` | List visible products for a store | MVP |
| GET | `/api/v1/public/stores/{storeId}/products/{productId}` | `getPublicProduct` | Read public product details and modifiers | MVP |
| GET | `/api/v1/seller/stores` | `listSellerStores` | List stores owned by the authenticated seller | MVP |
| POST | `/api/v1/seller/stores` | `createSellerStore` | Create an owned store | MVP |
| GET | `/api/v1/seller/stores/{storeId}` | `getSellerStore` | Read details of an owned store | MVP |
| PATCH | `/api/v1/seller/stores/{storeId}` | `updateSellerStore` | Update store profile, delivery radius and closure status | MVP |
| PUT | `/api/v1/seller/stores/{storeId}/opening-hours` | `replaceStoreOpeningHours` | Replace weekly opening hours for a store | MVP |
| GET | `/api/v1/seller/stores/{storeId}/categories` | `listSellerCategories` | List all categories for an owned store | MVP |
| POST | `/api/v1/seller/stores/{storeId}/categories` | `createCategory` | Create a product category | MVP |
| PATCH | `/api/v1/seller/stores/{storeId}/categories/{categoryId}` | `updateCategory` | Update a product category | MVP |
| DELETE | `/api/v1/seller/stores/{storeId}/categories/{categoryId}` | `deleteCategory` | Delete an empty category | MVP |
| GET | `/api/v1/seller/stores/{storeId}/products` | `listSellerProducts` | List products in an owned store | MVP |
| POST | `/api/v1/seller/stores/{storeId}/products` | `createProduct` | Create a menu product with optional modifiers | MVP |
| GET | `/api/v1/seller/stores/{storeId}/products/{productId}` | `getSellerProduct` | Read full product details for management | MVP |
| PATCH | `/api/v1/seller/stores/{storeId}/products/{productId}` | `updateProduct` | Update product metadata, pricing or visibility | MVP |
| DELETE | `/api/v1/seller/stores/{storeId}/products/{productId}` | `deleteProduct` | Soft-delete (archive) a product | MVP |
| PUT | `/api/v1/seller/stores/{storeId}/products/{productId}/modifiers` | `replaceProductModifiers` | Replace modifier groups and options for a product | MVP |
| GET | `/api/v1/seller/stores/{storeId}/dashboard` | `getSellerDashboard` | Read seller store dashboard metrics | MVP |
| GET | `/api/v1/seller/stores/{storeId}/reports/export` | `exportSellerReport` | Export seller report as Excel (.xlsx) | MVP |
| POST | `/api/v1/admin/users` | `adminCreateUser` | Admin provisions an account with one primary role | MVP |
| GET | `/api/v1/admin/users` | `adminListUsers` | List and filter platform users | MVP |
| GET | `/api/v1/admin/users/{userId}` | `adminGetUser` | Read user details | MVP |
| PATCH | `/api/v1/admin/users/{userId}/status` | `adminUpdateUserStatus` | Activate or suspend a user account | MVP |
| POST | `/api/v1/admin/stores` | `adminCreateStore` | Create a new store or branch (active immediately) | MVP |
| GET | `/api/v1/admin/stores` | `adminListStores` | List and filter all stores/branches | MVP |
| GET | `/api/v1/admin/stores/{storeId}` | `adminGetStore` | Read store details for moderation | MVP |
| PATCH | `/api/v1/admin/stores/{storeId}/status` | `adminUpdateStoreStatus` | Activate or suspend a store/branch | MVP |
| PUT | `/api/v1/admin/stores/{storeId}/members` | `adminAssignStoreMember` | Assign or update a seller/staff member for a store | deferred |
| GET | `/api/v1/admin/dashboard` | `getAdminDashboard` | Read platform-wide admin dashboard metrics | MVP |
| GET | `/api/v1/admin/reports/export` | `exportAdminReport` | Export platform report as Excel (.xlsx) | MVP |
| PATCH | `/api/v1/seller/stores/{storeId}/products/{productId}/variants/{variantId}/inventory` | `updateProductInventory` | Adjust product stock quantity and availability | MVP |
| POST | `/api/v1/seller/stores/{storeId}/products/{productId}/variants` | `createProductVariant` | Add a purchasable variant | MVP |
| PATCH | `/api/v1/seller/stores/{storeId}/products/{productId}/variants/{variantId}` | `updateProductVariant` | Update variant price or attributes | MVP |
| GET | `/api/v1/seller/stores/{storeId}/products/{productId}/variants/{variantId}/inventory-adjustments` | `listVariantAdjustments` | List variant inventory history | MVP |
| PUT | `/api/v1/seller/stores/{storeId}/products/{productId}/images` | `replaceProductImages` | Set ordered product images | MVP |
