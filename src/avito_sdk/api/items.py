"""
API для работы с объявлениями Avito
"""

from typing import Optional, Dict, Any


class ItemsAPI:
    def __init__(self, client):
        self.client = client

    def get_items(self, limit: int = 50, offset: int = 0, status: Optional[str] = None) -> Dict[str, Any]:
        params = {"limit": limit, "offset": offset}
        if status:
            params["status"] = status
        return self.client.get("/core/v1/items", params=params)

    def get_item(self, item_id: int) -> Dict[str, Any]:
        return self.client.get(f"/core/v1/items/{item_id}")

    def get_stats(self, item_id: int) -> Dict[str, Any]:
        return self.client.get(f"/core/v1/items/{item_id}/stats")

    def apply_vas(self, item_id: int, vas_type: str) -> Dict[str, Any]:
        return self.client.post(f"/core/v1/items/{item_id}/vas", json_data={"type": vas_type})
