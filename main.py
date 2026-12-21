from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from database import init_db, save_scan, get_scans
from analyzer import analyze_code 

app = FastAPI(title="DeBugger", description="Code syntax analyzer and bug catcher", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()

class CodeRequest(BaseModel):
    code: str

@app.post("/analyzer")
def analyze_endpoint(request: CodeRequest):
    report = analyze_code(request.code)
    save_scan(request.code, report["explanation"], report["fixed_code"])
    return report

@app.get("/history")
def history_endpoint():
    return get_scans()