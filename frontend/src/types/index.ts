export type Detection={id:number;label:string;confidence:number;xyxy:number[]};
export type Prediction={width:number;height:number;latency_ms:number;detections:Detection[];model:string;confidence_threshold:number;iou_threshold:number;image_size:number};
