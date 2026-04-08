"""
API для работы с автозагрузкой Avito
"""

from typing import Dict, Any


class AutoloadAPI:
    def __init__(self, client):
        self.client = client

    def get_profile(self) -> Dict[str, Any]:
        return self.client.get("/autoload/v2/profile")

    def get_reports(self, per_page: int = 50, page: int = 0) -> Dict[str, Any]:
        return self.client.get("/autoload/v2/reports", params={"per_page": per_page, "page": page})

    def get_report_by_id(self, report_id: int) -> Dict[str, Any]:
        return self.client.get(f"/autoload/v3/reports/{report_id}")

    def upload(self) -> Dict[str, Any]:
        return self.client.post("/autoload/v1/upload")

    def get_category_tree(self) -> Dict[str, Any]:
        return self.client.get("/autoload/v1/user-docs/tree")

    def get_category_fields(self, node_slug: str) -> Dict[str, Any]:
        return self.client.get(f"/autoload/v1/user-docs/node/{node_slug}/fields")
