

from fastapi import FastAPI

from app.api.db_ready import ready_router
from app.api.health import health_router

app = FastAPI(title="CloudWay API")
app.include_router(health_router)
app.include_router(ready_router)

@app.get("/")
def root():
    return {"msg": "API working correctly."}