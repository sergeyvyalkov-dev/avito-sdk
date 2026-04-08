"""
API для работы с мессенджером Avito
"""

from typing import Dict, Any


class MessengerAPI:
    def __init__(self, client):
        self.client = client

    def get_chats(self, limit: int = 50, offset: int = 0) -> Dict[str, Any]:
        return self.client.get("/messenger/v1/chats", params={"limit": limit, "offset": offset})

    def get_messages(self, chat_id: str, limit: int = 50, offset: int = 0) -> Dict[str, Any]:
        return self.client.get(f"/messenger/v1/chats/{chat_id}/messages", params={"limit": limit, "offset": offset})

    def send_message(self, chat_id: str, message: str) -> Dict[str, Any]:
        return self.client.post(f"/messenger/v1/chats/{chat_id}/messages", json_data={"message": message})
