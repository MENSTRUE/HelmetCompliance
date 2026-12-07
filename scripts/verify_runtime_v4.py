"""Local trusted checkpoint verification; no training or downloads."""
import sys,json,hashlib
from pathlib import Path
from io import BytesIO
from PIL import Image
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'backend'))
from fastapi.testclient import TestClient
from app.main import app
from app.core.config import SHA,MODEL
assert hashlib.sha256(MODEL.read_bytes()).hexdigest()==SHA
b=BytesIO(); Image.new('RGB',(640,480),(110,110,110)).save(b,format='PNG')
with TestClient(app) as c:
    h=c.get('/health').json(); assert h['model_ready'],h
    r=c.post('/api/v1/predict',files={'file':('synthetic.png',b.getvalue(),'image/png')}); assert r.status_code==200,r.text
    assert r.json()['width']==640 and r.json()['height']==480
    report={'pytorch_api_smoke':'PASS','checkpoint_sha256':SHA,'synthetic_input':True,'response':r.json(),'accuracy_verified':False}
try:
    import onnxruntime as ort
    import torch
    from app.inference.detector import detector
    p=ROOT/'models/v4/champion.onnx'; assert hashlib.sha256(p.read_bytes()).hexdigest()=='450400e774961a24e71f56a55f4c45f67e3308d2e769d3e1e4fb0f6765c9baa6'
    session=ort.InferenceSession(str(p),providers=['CPUExecutionProvider']); x=np.zeros((1,3,640,640),dtype=np.float32)
    out=session.run(None,{session.get_inputs()[0].name:x})[0]; assert np.isfinite(out).all()
    with torch.inference_mode(): y=detector.model.model.eval()(torch.from_numpy(x)); y=y[0] if isinstance(y,(tuple,list)) else y
    a=y.detach().cpu().numpy(); assert a.shape==out.shape
    report['onnx']={'smoke':'PASS','shape':list(out.shape),'max_abs_difference':float(np.max(np.abs(a-out))),'parity_rtol_1e_3_atol_1e_2':bool(np.allclose(a,out,rtol=.001,atol=.01))}
except Exception as e: report['onnx']={'status':'NOT VERIFIED','reason':str(e)}
p=ROOT/'reports/v4/runtime_verification.json';p.write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
