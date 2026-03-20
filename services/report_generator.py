import os
from anthropic import Anthropic
from typing import List
from models.schemas import AdMetric


def generate_summary_table(metrics: List[AdMetric]) -> str:
    header = "| 캠페인 | 노출 | 클릭 | CTR | 비용 | 전환 | CPA |"
    divider = "|--------|------|------|-----|------|------|-----|"
    rows = []
    for m in metrics:
        cpa = f"{m.cpa:,.0f}" if m.cpa else "-"
        rows.append(
            f"| {m.campaign} | {m.impressions:,} | {m.clicks:,} | {m.ctr}% | {m.spend:,.0f} | {m.conversions:,} | {cpa} |"
        )
    return "\n".join([header, divider] + rows)


def generate_insights(metrics: List[AdMetric], period: str) -> str:
    total_spend = sum(m.spend for m in metrics)
    total_clicks = sum(m.clicks for m in metrics)
    total_impressions = sum(m.impressions for m in metrics)
    total_conversions = sum(m.conversions for m in metrics)

    table = generate_summary_table(metrics)
    prompt = f"""광고 성과 데이터를 분석하고 한국어로 인사이트를 제공해주세요.

기간: {period}
총 비용: {total_spend:,.0f}원 | 총 노출: {total_impressions:,} | 총 클릭: {total_clicks:,} | 총 전환: {total_conversions:,}

캠페인별 데이터:
{table}

다음을 포함해서 분석해주세요:
1. 전체 성과 요약 (2-3문장)
2. 가장 잘 된 캠페인과 이유
3. 개선이 필요한 캠페인과 구체적 제안
4. 다음 기간 액션 아이템 3가지"""

    client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text


def build_confluence_body(metrics: List[AdMetric], insights: str, period: str) -> str:
    rows_html = ""
    for m in metrics:
        cpa = f"{m.cpa:,.0f}" if m.cpa else "-"
        rows_html += f"""        <tr>
            <td>{m.campaign}</td>
            <td style="text-align:right">{m.impressions:,}</td>
            <td style="text-align:right">{m.clicks:,}</td>
            <td style="text-align:right">{m.ctr}%</td>
            <td style="text-align:right">{m.spend:,.0f}</td>
            <td style="text-align:right">{m.conversions:,}</td>
            <td style="text-align:right">{cpa}</td>
        </tr>\n"""

    insights_html = "".join(
        f"<p>{line}</p>" for line in insights.split("\n") if line.strip()
    )

    return f"""<h1>광고 성과 리포트 - {period}</h1>
<h2>캠페인별 성과</h2>
<table>
    <thead>
        <tr>
            <th>캠페인</th>
            <th>노출</th>
            <th>클릭</th>
            <th>CTR</th>
            <th>비용(원)</th>
            <th>전환</th>
            <th>CPA(원)</th>
        </tr>
    </thead>
    <tbody>
{rows_html}    </tbody>
</table>
<h2>AI 인사이트 분석</h2>
{insights_html}"""
