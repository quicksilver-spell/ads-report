import pandas as pd
import io
from typing import List
from models.schemas import AdMetric

COLUMN_ALIASES = {
    "campaign": ["campaign", "campaign name", "campaign_name", "캠페인", "캠페인명"],
    "impressions": ["impressions", "impr.", "impr", "impression", "노출", "노출수"],
    "clicks": ["clicks", "click", "클릭", "클릭수"],
    "spend": ["spend", "cost", "amount spent", "비용", "지출", "금액"],
    "conversions": ["conversions", "conversion", "conv.", "conv", "전환", "전환수"],
}


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    rename_map = {}
    lower_cols = {col.strip().lower(): col for col in df.columns}

    for target, aliases in COLUMN_ALIASES.items():
        for alias in aliases:
            if alias.lower() in lower_cols:
                rename_map[lower_cols[alias.lower()]] = target
                break

    return df.rename(columns=rename_map)


def parse_csv(content: bytes) -> List[AdMetric]:
    df = pd.read_csv(io.BytesIO(content))
    df = normalize_columns(df)

    required = {"campaign", "impressions", "clicks", "spend"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"필수 컬럼 없음: {', '.join(sorted(missing))}")

    metrics = []
    for _, row in df.iterrows():
        conv_val = row.get("conversions")
        conversions = int(conv_val) if pd.notna(conv_val) else 0
        metrics.append(AdMetric(
            campaign=str(row["campaign"]),
            impressions=int(row["impressions"]),
            clicks=int(row["clicks"]),
            spend=float(str(row["spend"]).replace(",", "")),
            conversions=conversions,
        ))

    return metrics
