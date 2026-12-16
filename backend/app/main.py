

from fastapi import FastAPI

from app.api.health import health_router

app = FastAPI(title="CloudWay API")
app.include_router(health_router)

@app.get("/")
def root():
    return {"msg": "API working correctly."}