import os
import hashlib, threading, time
from app.core.config import MODEL,SHA
class Detector:
    def __init__(self):
        self.lock=threading.Lock(); self.model=None; self.error=None
    def load(self):
        try:
            if hashlib.sha256(MODEL.read_bytes()).hexdigest()!=SHA: raise ValueError('Checkpoint SHA-256 mismatch')
            from ultralytics import YOLO
            model=YOLO(str(MODEL))
            if dict(model.names)!={0:'helmet',1:'no_helmet'}: raise ValueError('Unexpected class mapping')
            import torch
            requested = os.getenv("HELMET_DEVICE", "auto").lower()
            if requested == "auto":
                self.device = "cuda:0" if torch.cuda.is_available() else "cpu"
            elif requested in ("cpu", "cuda:0"):
                self.device = requested
            else:
                raise ValueError("Unsupported inference device")
            if self.device == "cuda:0" and not torch.cuda.is_available():
                raise RuntimeError("CUDA requested but unavailable")
            model.to(self.device)
            self.model=model; self.error=None
            print(f"Inference device: {self.device}", flush=True)
        except Exception as e:
            self.error=f'{type(e).__name__}: model unavailable; inspect local server logs'; print(repr(e),flush=True)
    def predict(self,image,conf,iou,size):
        with self.lock:
            t=time.perf_counter()
            r=self.model.predict(image,conf=conf,iou=iou,imgsz=size,device=self.device,verbose=False,max_det=300)[0]
            elapsed=(time.perf_counter()-t)*1000
            rows=[]
            for i,(box,c,s) in enumerate(zip(r.boxes.xyxy.cpu().tolist(),r.boxes.cls.cpu().tolist(),r.boxes.conf.cpu().tolist())):
                rows.append(dict(id=i+1,label=r.names[int(c)],confidence=s,xyxy=box))
        return dict(width=image.width,height=image.height,latency_ms=elapsed,detections=rows,model='YOLO11n V4',confidence_threshold=conf,iou_threshold=iou,image_size=size)
detector=Detector()
