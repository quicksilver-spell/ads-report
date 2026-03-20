import os
import httpx
from typing import Optional


class ConfluenceClient:
    def __init__(self):
        self.base_url = os.environ["CONFLUENCE_URL"].rstrip("/")
        self.email = os.environ["CONFLUENCE_EMAIL"]
        self.token = os.environ["CONFLUENCE_API_TOKEN"]

    def create_page(
        self,
        space_key: str,
        title: str,
        body: str,
        parent_id: Optional[str] = None,
    ) -> dict:
        payload = {
            "type": "page",
            "title": title,
            "space": {"key": space_key},
            "body": {
                "storage": {
                    "value": body,
                    "representation": "storage",
                }
            },
        }
        if parent_id:
            payload["ancestors"] = [{"id": parent_id}]

        resp = httpx.post(
            f"{self.base_url}/rest/api/content",
            json=payload,
            auth=(self.email, self.token),
            timeout=30,
        )
        resp.raise_for_status()
        return resp.json()

    def get_page_url(self, page: dict) -> str:
        return f"{self.base_url}/wiki{page['_links']['webui']}"
