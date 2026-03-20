from pydantic import BaseModel
from typing import Optional


class AdMetric(BaseModel):
    campaign: str
    impressions: int
    clicks: int
    spend: float
    conversions: int = 0

    @property
    def ctr(self) -> float:
        if self.impressions == 0:
            return 0.0
        return round(self.clicks / self.impressions * 100, 2)

    @property
    def cpa(self) -> Optional[float]:
        if self.conversions == 0:
            return None
        return round(self.spend / self.conversions, 2)


class ReportRequest(BaseModel):
    title: str
    period: str
    space_key: str
    parent_page_id: Optional[str] = None


class ReportResult(BaseModel):
    success: bool
    confluence_url: Optional[str] = None
    error: Optional[str] = None
