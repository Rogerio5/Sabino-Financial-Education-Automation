from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="Sabino Financial Education Automation", version="1.0.0-rc1")
app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}
