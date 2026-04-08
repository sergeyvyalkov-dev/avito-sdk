"""
API для работы с пользователем Avito
"""

from typing import Dict, Any


class UserAPI:
    def __init__(self, client):
        self.client = client

    def get_me(self) -> Dict[str, Any]:
        return self.client.get("/core/v1/me")

    def get_balance(self) -> Dict[str, Any]:
        return self.client.get("/core/v1/me/balance")

    def get_operations(self, limit: int = 50, offset: int = 0) -> Dict[str, Any]:
        return self.client.get("/core/v1/me/operations", params={"limit": limit, "offset": offset})
