# AGENTS.md

## Project Context

HelmetCompliance is Day 51 of 100 Days of Projects.

The existing YOLO11n V4 experiment must be preserved.
Do not retrain unless a documented technical reason exists.

## Source-of-Truth Priority

1. Original executed notebooks.
2. Original experiment reports and metrics.
3. Verified model checkpoints and checksums.
4. Actual implementation and test results.
5. Documentation.

Resolve inconsistencies explicitly. Never invent evidence.

## Filesystem Invariants

Preserve these root directories:

- notebooks/
- models/
- reports/
- assets/
- backend/
- frontend/
- docs/
- scripts/

Do not create datasets/ at repository root.
Do not rename or remove existing directories without approval.
Do not overwrite existing artifacts without inspection.
Do not create empty application code or fake notebooks.

## Required Workflow

Phase 0: Repository and source audit.
Phase 1: Data and model verification.
Phase 2: Backend inference.
Phase 3: Frontend application.
Phase 4: Integration, testing and documentation.

## Model Integrity

Preserve the original class ordering and checkpoint lineage.
Verify model input, preprocessing, output and file checksum.
Keep validation and test results separate.
Do not claim ONNX runtime parity without actual verification.

## Dataset Handling

Record original dataset URL, exact version, license,
attribution, access date if available, and source checksums.

Avoid committing raw datasets or unreviewed source images.
Do not merge incompatible annotation ontologies.
Document exact and near-duplicate audit limitations.

## Backend Engineering

Use modular FastAPI architecture.
Validate image input and decoded dimensions.
Implement model loading and explicit inference contracts.
Return actual predictions and measured latency.
Handle errors and implement API tests.

## Frontend Engineering

Connect the interface to the actual backend.
Provide loading, error and empty states.
Do not fabricate inference results.
Maintain responsive and accessible interaction.

## Security

Never commit secrets, credentials, private data or local
environment configuration.
Load model files only from trusted sources.
Review uploaded images and metadata for privacy risks.

## Documentation

Maintain equivalent English and Indonesian documentation.
Document original dataset links and model provenance.
Include real plots and application screenshots using
valid relative paths.

## Scientific Integrity

Distinguish implemented, planned, verified and assumed.
Distinguish research prototype from production readiness.
Do not represent detector labels as verified legal violations.
Do not optimize model selection using test outcomes.

## Definition of Done

- Original artifacts verified.
- Model contract verified.
- Backend tests executed.
- Frontend connected to actual inference.
- Integration tests executed.
- Known limitations documented.
- Bilingual documentation synchronized.
- Git diff reviewed.
- No secrets or unreviewed large binaries staged.

## Git Hygiene

Use focused professional commits.
Never force push without explicit authorization.
Do not silently discard existing changes.
