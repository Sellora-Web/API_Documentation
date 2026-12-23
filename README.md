# Sellora API documentation

Start with the [Member 3 API inventory](docs/member-3-api-list.md). This design-first project uses OpenAPI 3.1, modular YAML and the open-source Swagger UI. The 23 draft operations cover QR bank transfers, inbox notifications, customer chat, human handoff and Messenger/Zalo callbacks.

## Review locally

Open this directory in VS Code and choose **Open with Live Server** on index.html. Alternatively, run `python -m http.server 8000 --bind 127.0.0.1` here and visit http://127.0.0.1:8000/. Swagger UI loads pinned assets from a CDN and needs internet access. Filter by tag or expand an operation to inspect its examples.

## Layout and collaboration

- openapi.yaml indexes role-specific Path Items under paths/. Public and admin directories are reserved.
- components/ contains domain schemas, examples, security, responses, parameters and request headers.
- docs/ contains the inventory, API guidelines, integration contracts, asynchronous alternatives and required email, support desk and channel interfaces.

Work on a feature branch per domain. Add a named Path Item in the role module, reference it from the root, and update the inventory in the same pull request. Give each method a unique operationId. Add reusable models in components/schemas and examples in components/examples. Resolve references relative to the containing file. Request review from the owning member for changes to dependencies. Validate with `openapi-spec-validator openapi.yaml` and inspect Swagger UI before merging. Use /api/v1, resource nouns and camelCase fields. Coordinate breaking changes under a new major URL version.

## Hosting

For GitHub Pages, publish the contents of this directory at the root of the publishing branch, including .nojekyll. Select that branch and root in Settings > Pages. All specification paths are relative. To connect a future Render service, add its approved HTTPS origin to the root servers array. Paths already include /api/v1. Configure CORS on that service for the documentation origin. Enable selected Swagger UI submission methods only after team approval.

## Decisions for review

Confirm payment provider and callback format, reconciliation and multi-store allocation, notification preferences and retry limits, chat retention, and polling versus WebSocket. See [integration contracts](docs/integration-contracts.md) and [status updates](docs/asynchronous-api.md).
