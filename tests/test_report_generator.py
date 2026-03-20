from services.report_generator import generate_summary_table, build_confluence_body
from models.schemas import AdMetric


def test_summary_table_has_headers(sample_metrics):
    table = generate_summary_table(sample_metrics)
    assert "캠페인" in table
    assert "CTR" in table
    assert "CPA" in table


def test_summary_table_contains_campaign_data(sample_metrics):
    table = generate_summary_table(sample_metrics)
    assert "Campaign A" in table
    assert "Campaign B" in table


def test_summary_table_formats_ctr(sample_metrics):
    table = generate_summary_table(sample_metrics)
    assert "5.0%" in table


def test_summary_table_shows_dash_for_no_cpa(sample_metrics):
    table = generate_summary_table(sample_metrics)
    assert "- |" in table


def test_confluence_body_contains_period(sample_metrics):
    body = build_confluence_body(sample_metrics, "인사이트 내용", "2025년 1월")
    assert "2025년 1월" in body


def test_confluence_body_has_html_table(sample_metrics):
    body = build_confluence_body(sample_metrics, "인사이트", "2025년 1월")
    assert "<table>" in body
    assert "Campaign A" in body


def test_confluence_body_includes_insights(sample_metrics):
    body = build_confluence_body(sample_metrics, "AI 분석 결과입니다", "2025년 1월")
    assert "AI 분석 결과입니다" in body
