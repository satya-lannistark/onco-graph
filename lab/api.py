TITLE = 'OncoGraph'

from pathlib import Path
import json
from fastapi import FastAPI,HTTPException
from fastapi.responses import HTMLResponse
from .core import run
BASE=Path(__file__).parent
app=FastAPI(title=TITLE, version="0.1.0",description="Independent synthetic-data research prototype; not for clinical use.")
@app.get("/",response_class=HTMLResponse)
def dashboard():return (BASE/"dashboard.html").read_text(encoding="utf-8")
@app.get("/health")
def health():return {"status":"ok","version":"0.1.0","research_only":True}
@app.get("/api/example")
def example():return json.loads((BASE/"example.json").read_text(encoding="utf-8"))
@app.post("/api/run")
def execute(body:dict):
    if body.get("synthetic_only") is not True:raise HTTPException(400,"Confirm synthetic data only")
    payload=body.get("payload")
    if not isinstance(payload,dict):raise HTTPException(422,"Payload must be an object")
    if len(json.dumps(payload))>150000:raise HTTPException(413,"Payload too large")
    try:return run(payload)
    except (ValueError,TypeError,KeyError,AttributeError,OverflowError) as exc:raise HTTPException(422,str(exc)) from exc
