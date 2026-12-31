from fastapi import FastAPI

app = FastAPI(title="Mugify")


@app.get("/health")
async def health():
    return {"status": "ok"}
