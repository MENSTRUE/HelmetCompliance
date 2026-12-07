# HelmetCompliance application V1

The app uses the original V4 PyTorch checkpoint, validated by SHA-256 and class order. CPU inference only. The ONNX file is not used for serving. Run the local verification script before starting the API. API tests use synthetic images and a mocked detector for the response-contract test; they do not establish accuracy. The frontend requires npm install and a successful build on the user's machine.

API: GET /health, GET /api/v1/model, POST /api/v1/predict (multipart file, confidence, iou, image_size). Uploads are not intentionally persisted by application code; multipart parser may spool to temporary storage. Local development only, no authentication or production request-body limiting proxy. Model files must be trusted. No legal compliance claim. Model reports are source-provided test results, not an independent blind test.

ID: Aplikasi memakai checkpoint PyTorch V4 asli dengan validasi SHA-256 dan urutan kelas. Inferensi CPU lokal, bukan sistem penegakan hukum. Pengujian sintetis bukan bukti akurasi. ONNX tidak dipakai untuk serving. Jangan publikasikan gambar, notebook, manifest atau model tanpa audit hak penggunaan dan privasi.
