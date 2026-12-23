# Sellora API documentation

Start with the [Member 1 API inventory](docs/member-1-api-list.md) and [Member 3 API inventory](docs/member-3-api-list.md). This design-first project uses OpenAPI 3.1, modular YAML and the open-source Swagger UI. The 72 draft operations cover auth, users, stores, catalog & modifiers, reports, COD and QR bank transfers, inbox notifications, customer chat, human handoff and Messenger/Zalo callbacks.

## Review locally

Open this directory in VS Code and choose **Open with Live Server** on index.html. Alternatively, run `python -m http.server 8000 --bind 127.0.0.1` here and visit http://127.0.0.1:8000/. Swagger UI loads pinned assets from a CDN and needs internet access. Filter by tag or expand an operation to inspect its examples.

## Layout and collaboration

- openapi.yaml indexes role-specific Path Items under paths/. Public and admin directories are reserved.
- components/ contains domain schemas, examples, security, responses, parameters and request headers.
- docs/ contains the inventory, API guidelines, integration contracts, asynchronous alternatives and required email, support desk and channel interfaces.

Work on a feature branch per domain. Add a named Path Item in the role module, reference it from the root, and update the inventory in the same pull request. Give each method a unique operationId. Add reusable models in components/schemas and examples in components/examples. Resolve references relative to the containing file. Request review from the owning member for changes to dependencies. Validate with `openapi-spec-validator openapi.yaml` and inspect Swagger UI before merging. Use /api/v1, resource nouns and camelCase fields. Coordinate breaking changes under a new major URL version.

## Hosting

For GitHub Pages, publish the contents of this directory at the root of the publishing branch, including .nojekyll. Select that branch and root in Settings > Pages. All specification paths are relative. To connect a future Render service, add its approved HTTPS origin to the root servers array. Paths already include /api/v1. Configure CORS on that service for the documentation origin. Enable selected Swagger UI submission methods only after team approval.

## Confirmed decisions & open reviews

Confirmed:
- **Payment methods:** Support both QR bank transfer (`qr`, 10-minute expiry with stock reservation/release) and cash on delivery (`cod`).
- **Single-store orders:** Each cart and order belongs to exactly one store (`single-store` rule for MVP).
- **Money format:** Integer `amountMinor` with order `currency`. For `VND`, 0 decimal places apply (`150000` = 150,000 VND).
- **Error validation:** `Error` schema includes optional `fieldErrors` (`[{ field, message }]`) for `400`/`422` responses.
- **Realtime transport:** WebSocket is the primary transport for live updates; HTTP polling remains a fallback.

Still open for review:
- Confirm QR payment provider and callback format, reconciliation rules, notification retry limits, chat retention, and WebSocket framing/auth details (STOMP vs raw WSS). See [integration contracts](docs/integration-contracts.md) and [status updates](docs/asynchronous-api.md).
