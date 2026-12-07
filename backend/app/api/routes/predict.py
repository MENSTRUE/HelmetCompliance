from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from starlette.concurrency import run_in_threadpool
from app.inference.detector import detector
from app.services.images import decode
from app.schemas.prediction import Prediction
from app.core.config import MAX_BYTES,SHA
router=APIRouter()
@router.get('/health')
def health(): return {'status':'ok','model_ready':detector.model is not None,'error':detector.error}
@router.get('/api/v1/model')
def model_info(): return {'name':'YOLO11n V4','classes':['helmet','no_helmet'],'sha256':SHA,'ready':detector.model is not None,'scope':'Exploratory object detection; not legal compliance verification.'}
@router.post('/api/v1/predict',response_model=Prediction)
async def predict(file:UploadFile=File(...),confidence:float=Form(.25,ge=.05,le=.95),iou:float=Form(.45,ge=.1,le=.9),image_size:int=Form(640)):
    try:
        if image_size not in (320,640,960): raise HTTPException(422,'Unsupported image size')
        raw=await file.read(MAX_BYTES+1)
        image=await run_in_threadpool(decode,raw)
        if detector.model is None: raise HTTPException(503,'Verified model unavailable')
        return await run_in_threadpool(detector.predict,image,confidence,iou,image_size)
    finally: await file.close()
