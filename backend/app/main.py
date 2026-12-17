from fastapi import FastAPI

app = FastAPI(
    title="AI Knowledge Assistant",
    description="AI-powered document knowledge assistant API",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {
        "message": "AI Knowledge Assistant API",
        "status": "success",
    }
