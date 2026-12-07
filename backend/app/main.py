from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.concurrency import run_in_threadpool
from app.inference.detector import detector
from app.api.routes.predict import router
@asynccontextmanager
async def lifespan(app):
    await run_in_threadpool(detector.load)
    yield
app=FastAPI(title='HelmetCompliance',version='0.1.0',lifespan=lifespan)
app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:5173','http://127.0.0.1:5173'],allow_methods=['GET','POST'],allow_headers=['*'])
app.include_router(router)
