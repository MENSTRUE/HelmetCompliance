# Model Registry

This directory records model checkpoints and inference
contracts for HelmetCompliance.

## Expected Model

- Research version: V4
- Architecture: YOLO11n
- Task: two-class object detection
- Classes: helmet, no_helmet
- Resolution: 640 pixels

## Pending Verification

Import the actual PyTorch and ONNX artifacts.
Record their original names, sizes, SHA-256 checksums,
model metadata and source experiment.

The proposed serving path is models/v4/champion_best.pt.
Confirm the source checkpoint before installing it there.

Large or restricted binaries must not be pushed blindly.

Do not load untrusted checkpoint files or claim runtime
compatibility before testing the actual model.
