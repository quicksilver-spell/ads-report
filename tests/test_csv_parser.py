import pytest
from services.csv_parser import parse_csv


def test_parse_standard_csv(sample_csv):
    metrics = parse_csv(sample_csv)
    assert len(metrics) == 2
    assert metrics[0].campaign == "Campaign A"
    assert metrics[0].impressions == 10000
    assert metrics[0].clicks == 500
    assert metrics[0].spend == 50000.0
    assert metrics[0].conversions == 25


def test_parse_csv_korean_columns():
    content = "캠페인,노출수,클릭수,비용,전환수\n테스트 캠페인,1000,50,10000,5\n".encode("utf-8")
    metrics = parse_csv(content)
    assert len(metrics) == 1
    assert metrics[0].campaign == "테스트 캠페인"
    assert metrics[0].impressions == 1000


def test_parse_csv_missing_required_column():
    content = b"campaign,impressions,clicks\nTest,1000,50"
    with pytest.raises(ValueError, match="필수 컬럼 없음"):
        parse_csv(content)


def test_parse_csv_no_conversions_column():
    content = b"campaign,impressions,clicks,spend\nTest,1000,50,5000"
    metrics = parse_csv(content)
    assert metrics[0].conversions == 0


def test_ctr_calculation():
    content = b"campaign,impressions,clicks,spend\nTest,1000,50,5000"
    metrics = parse_csv(content)
    assert metrics[0].ctr == 5.0


def test_ctr_zero_impressions():
    content = b"campaign,impressions,clicks,spend\nTest,0,0,0"
    metrics = parse_csv(content)
    assert metrics[0].ctr == 0.0


def test_cpa_calculation():
    content = b"campaign,impressions,clicks,spend,conversions\nTest,1000,50,10000,5"
    metrics = parse_csv(content)
    assert metrics[0].cpa == 2000.0


def test_cpa_none_when_no_conversions():
    content = b"campaign,impressions,clicks,spend\nTest,1000,50,5000"
    metrics = parse_csv(content)
    assert metrics[0].cpa is None
