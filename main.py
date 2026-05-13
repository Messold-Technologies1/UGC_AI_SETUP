"""FastAPI application entrypoint for UGC AI."""

from fastapi import FastAPI

app = FastAPI(
    title="UGC AI",
    description="Agentic video engine API",
    version="0.1.0",
)


@app.get("/")
def hello_ugc_ai() -> dict[str, str]:
    return {"message": "Hello UGC AI"}
