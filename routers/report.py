import os
from pathlib import Path
from fastapi import APIRouter, HTTPException
from models.schemas import ReportRequest, ReportResult
from services.csv_parser import parse_csv
from services.report_generator import generate_insights, build_confluence_body
from services.confluence_client import ConfluenceClient

router = APIRouter(tags=["report"])

STORAGE = Path("/app/storage/uploads")


@router.post("/report/{file_id}", response_model=ReportResult)
async def generate_report(file_id: str, req: ReportRequest):
    csv_path = STORAGE / f"{file_id}.csv"
    if not csv_path.exists():
        raise HTTPException(status_code=404, detail="파일을 찾을 수 없습니다")

    try:
        metrics = parse_csv(csv_path.read_bytes())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    if not metrics:
        raise HTTPException(status_code=400, detail="데이터가 없습니다")

    try:
        insights = generate_insights(metrics, req.period)
    except KeyError:
        raise HTTPException(status_code=500, detail="ANTHROPIC_API_KEY 환경변수가 설정되지 않았습니다")

    body = build_confluence_body(metrics, insights, req.period)

    try:
        confluence = ConfluenceClient()
        page = confluence.create_page(
            space_key=req.space_key,
            title=req.title,
            body=body,
            parent_id=req.parent_page_id,
        )
        return ReportResult(success=True, confluence_url=confluence.get_page_url(page))
    except KeyError as e:
        return ReportResult(success=False, error=f"Confluence 설정 누락: {e}")
    except Exception as e:
        return ReportResult(success=False, error=str(e))
