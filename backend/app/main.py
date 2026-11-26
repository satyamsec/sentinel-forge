from fastapi import FastAPI

app = FastAPI(
    title="Sentinel Forge",
    version="0.1.0",
    description="Evidence-Centric DFIR and Security Event Correlation Platform"
)

@app.get("/")
def root():
    return {
        "status": "running",
        "project": "Sentinel Forge",
        "version": "0.1.0"
    }