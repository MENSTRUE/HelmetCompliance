# HelmetCompliance — English Overview

> The complete, authoritative documentation is in **Indonesian** ([`docs/id/`](../id/README.md)). This page is a concise English summary. Detailed English documents (dataset provenance, methodology, model card, etc.) are **not yet written**; coverage is therefore *not* equivalent to the Indonesian set.

Day 51 of 100 Days of Projects. A research prototype that detects `helmet` and `no_helmet` in traffic images with YOLO11n (fine-tuned from `yolo11n.pt`), plus a local FastAPI backend and React frontend. It is **not** a traffic-enforcement or legal-compliance system.

## Verified facts (audit 2026-12-08, `main` @ `7b19630`)

| Item | Value |
|---|---|
| Dataset used | Roboflow *Helmet and Number Plate Detection for Motorbike Safety* v3 — CC BY 4.0 — <https://universe.roboflow.com/helmet-and-number-plate-detection-project/helmet-and-number-plate-detection-for-motorbike-safety-iityz> |
| Raw → final images | 20,287 → 14,731 (train 13,259 / val 998 / test 474) after rejecting 508, removing 429 exact duplicates and 4,619 cross-split filename-family images |
| Held-out test (source-provided split, **not** an independent blind test) | mAP50 0.8876 · mAP50-95 0.5804 · P 0.8766 · R 0.8218 |
| Validation | mAP50 0.8849 · mAP50-95 0.5823 |
| Checkpoint | `best.pt`, 5,492,890 B, SHA-256 `09e688d25d9ff7ac85ba85e4f5b06a71b59246cf1cee5779f0463c282b07560f` — **not in Git; no verified download URL** |
| Tests | Backend: 5 passed (mock detector, no real model). Frontend: `npm ci` + build OK |

## Not verified / not done

Real-model inference in a clean environment; ONNX numerical parity; independent external evaluation; human verification of the annotation ontology; second backup of the checkpoint; licences of three unused source datasets; project licence (Ultralytics YOLO is AGPL-3.0 by default).

## Where to look

[Main README](../../README.md) · [Model card](../id/model_card.md) · [Recovery & backup](../id/pemulihan_dan_backup.md) · [Limitations](../id/limitations.md) · [Claims audit](../id/audit_klaim.md)

Sources: <https://www.kaggle.com/datasets/wafabila/day-51-dataset> · <https://www.kaggle.com/code/wafabila/helmetcompliance> · <https://github.com/MENSTRUE/HelmetCompliance>
