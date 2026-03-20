from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from routers import upload, report

app = FastAPI(title="Ads Report")

app.include_router(upload.router, prefix="/api")
app.include_router(report.router, prefix="/api")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def home():
    return Path("static/index.html").read_text()


@app.get("/health")
async def health():
    return {"status": "ok"}
