from fastapi import FastAPI

app = FastAPI(
    title="MovieVerse API",
    description="Production-style Movie Streaming Platform API",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to MovieVerse API "
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }