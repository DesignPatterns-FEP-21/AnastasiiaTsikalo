from fastapi import FastAPI
from api.endpoints import router
import uvicorn


app = FastAPI(title="Drone Mission API", version="1.0.0")
app.include_router(router)


@app.get("/")
def read_root():
    return {"message": "Drone Mission API is running"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)