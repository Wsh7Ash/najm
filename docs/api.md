# API

OpenAPI 3.1 lives at `docs/openapi.yaml`. The standard local endpoints are:

- `GET /health`
- `GET /api/v1/summary`
- `GET /api/v1/samples`
- `POST /api/v1/demo/run`

Project-specific contract endpoints:

- `GET /api/v1/satellites`
- `GET /api/v1/satellites/{id}/telemetry`
- `GET /api/v1/ground-stations`
- `POST /api/v1/simulations/passes`
- `POST /api/v1/captures/synthetic`
- `GET /api/v1/imagery-products`

The MVP returns synthetic mock-adapter payloads for contract endpoints that are
not part of the core local demo path. These responses are intentional: they let
client code exercise workflows without connecting to regulated, private, or
unsafe external systems.
