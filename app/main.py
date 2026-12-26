from fastapi import FastAPI

app = FastAPI(title="Cleaning Market")


@app.get("/health")
def health_check():
    return {"status": "ok"}