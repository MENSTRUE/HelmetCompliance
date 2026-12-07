# HelmetCompliance

**Day 51 / 100 Days of Projects**

Motorcycle helmet object detection research prototype
using YOLO11n and audited real-world image datasets.

## Problem Statement

Motorcycle helmet use is an important road safety issue.
Manual visual inspection is difficult to scale across
large collections of traffic imagery.

HelmetCompliance investigates computer vision methods
for detecting objects annotated as helmet and no_helmet.

The detector is not a verified legal compliance or
automated traffic enforcement system.

## Current Status

- Research notebook: V4 experiment completed on Kaggle.
- Research artifacts: pending local import and verification.
- Backend: planned.
- Frontend: planned.
- Independent external evaluation: not yet performed.
- Production deployment: not implemented.

## Objectives

- Preserve reproducible research evidence.
- Audit image annotations and dataset provenance.
- Verify the original trained model.
- Implement a modular local inference API.
- Develop an interactive image inspection application.
- Maintain complete bilingual documentation.

## Before - Now - Next

| Phase | Status |
|---|---|
| Before | Multi-source dataset discovery and V3 preprocessing issues |
| Now | V4 single-source research experiment completed |
| Next | Import artifacts, verify checkpoint, implement application |

## Dataset Provenance

The research archive contains four Roboflow dataset sources.

The V4 experiment uses a single selected source rather than
assuming all source annotation semantics are compatible.

Exact source URLs, dataset versions, licensing conditions,
class mappings and checksums must be verified against
the original experiment artifacts before publication.

Working Kaggle dataset:

https://www.kaggle.com/datasets/wafabila/day-51-dataset

Research notebook:

https://www.kaggle.com/code/wafabila/helmetcompliance

## Model

- Architecture: YOLO11n
- Research version: V4
- Task: object detection
- Target classes: helmet, no_helmet
- Input configuration: 640 pixels

Evaluation metrics will be documented after local
verification of the original research reports.

## Repository Structure

- notebooks/: original research notebooks
- models/: checkpoint registry and model metadata
- reports/: experiment and evaluation evidence
- assets/: actual visual research evidence
- backend/: planned inference API
- frontend/: planned inspection application
- docs/: bilingual technical documentation
- scripts/: reproducibility and utility scripts

## Documentation

- [Indonesia](docs/id/README.md)
- [English](docs/en/README.md)
- [Documentation index](docs/README.md)

## Scientific Integrity

Validation metrics must not be represented as test metrics.
Model confidence must not be represented as accuracy.
Source-provided test evaluation is not independent external
blind evaluation.

No artificial results, screenshots or training evidence
may be presented as verified outputs.

## License

The project license has not yet been selected.
Dataset, pretrained model and third-party software rights
must be assessed separately.

## Repository

https://github.com/MENSTRUE/HelmetCompliance
