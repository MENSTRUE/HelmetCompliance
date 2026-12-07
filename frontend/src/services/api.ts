import type {Prediction} from '../types';
const BASE='http://127.0.0.1:8000';
export async function health(){const r=await fetch(BASE+'/health');if(!r.ok)throw Error('API unavailable');return r.json() as Promise<{model_ready:boolean}>}
export async function predict(file:File,confidence:number,iou:number,size:number):Promise<Prediction>{const b=new FormData();b.append('file',file);b.append('confidence',String(confidence));b.append('iou',String(iou));b.append('image_size',String(size));const r=await fetch(BASE+'/api/v1/predict',{method:'POST',body:b});if(!r.ok){const e=await r.json().catch(()=>({}));throw Error(typeof e.detail==='string'?e.detail:`Request failed (${r.status})`)}return r.json()}
