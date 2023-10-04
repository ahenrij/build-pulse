from fastapi import FastAPI
from routers import pipelines

app = FastAPI()

app.include_router(pipelines.router)

@app.get("/")
def root():
    return {"message": "Pipeline data extraction API"}