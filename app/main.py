from fastapi import FastAPI
from routers import router

app = FastAPI()

app.include_router(router.router)

@app.get("/")
def root():
    return {"message": "Pipeline data extraction API"}