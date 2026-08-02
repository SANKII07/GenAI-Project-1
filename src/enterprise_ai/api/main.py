from fastapi import FastAPI

app = FastAPI(
    title="Enterprise-AI-Platform",
    version = "0.1.0"
)


@app.get("/")
def root() -> dict[str,str]:
    return {"message":"Enterprise AI is running"}

@app.get("/health")
def health() -> dict[str,str]:
    return {'status':"healthy"}