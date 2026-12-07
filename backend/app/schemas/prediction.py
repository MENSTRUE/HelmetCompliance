from pydantic import BaseModel
class Detection(BaseModel):
    id:int
    label:str
    confidence:float
    xyxy:list[float]
class Prediction(BaseModel):
    width:int
    height:int
    latency_ms:float
    detections:list[Detection]
    model:str
    confidence_threshold:float
    iou_threshold:float
    image_size:int
