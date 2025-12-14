from fastapi import FastAPI
from .database import engine, Base
from .routers import pages

Base.metadata.create_all(bind=engine)

app = FastAPI(title="LinkedIn Insights Microservice", version="1.0.0")

app.include_router(pages.router, prefix="/api/v1", tags=["pages"])

@app.get("/")
def read_root():
    return {"message": "LinkedIn Insights API"}