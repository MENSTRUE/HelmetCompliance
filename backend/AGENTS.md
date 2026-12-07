# Backend Agent Instructions

Follow ../AGENTS.md.

Do not introduce inference code before verifying the
actual V4 model and its class ordering.

Use modular FastAPI architecture.
Separate validation, inference, schemas and routes.
Handle corrupted images and oversized uploads.
Return measured latency and actual predictions.
Test successful and invalid requests.
Avoid persistent storage of uploaded images by default.

Document dependency versions and runtime limitations.
