from fastapi.testclient import TestClient
from app.main import app
from app.inference.detector import detector
from io import BytesIO
from PIL import Image
client=TestClient(app)
def image():
    b=BytesIO(); Image.new('RGB',(32,24)).save(b,format='PNG'); return b.getvalue()
def test_health(): assert client.get('/health').status_code==200
def test_bad_image(): assert client.post('/api/v1/predict',files={'file':('a.png',b'bad','image/png')}).status_code==422
def test_invalid_threshold(): assert client.post('/api/v1/predict',files={'file':('a.png',image(),'image/png')},data={'confidence':2}).status_code==422
def test_unavailable(monkeypatch):
    monkeypatch.setattr(detector,'model',None)
    assert client.post('/api/v1/predict',files={'file':('a.png',image(),'image/png')}).status_code==503
def test_contract_mock(monkeypatch):
    monkeypatch.setattr(detector,'model',object())
    monkeypatch.setattr(detector,'predict',lambda im,c,i,s:dict(width=im.width,height=im.height,latency_ms=1,detections=[],model='test double',confidence_threshold=c,iou_threshold=i,image_size=s))
    r=client.post('/api/v1/predict',files={'file':('a.png',image(),'image/png')}); assert r.status_code==200 and r.json()['width']==32
