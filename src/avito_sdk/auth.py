"""
Модуль авторизации Avito SDK
"""

import requests
from typing import Optional
from datetime import datetime, timedelta


class AuthManager:
    """Управление токенами авторизации"""

    TOKEN_URL = "https://api.avito.ru/token"

    def __init__(self, client_id: str, client_secret: str):
        self.client_id = client_id
        self.client_secret = client_secret
        self._access_token: Optional[str] = None
        self._expires_at: Optional[datetime] = None

    def get_access_token(self) -> str:
        if self._is_expired():
            self._refresh()
        return self._access_token

    def _is_expired(self) -> bool:
        if not self._access_token or not self._expires_at:
            return True
        return datetime.now() >= self._expires_at

    def _refresh(self):
        response = requests.post(
            self.TOKEN_URL,
            data={
                "client_id": self.client_id,
                "client_secret": self.client_secret,
                "grant_type": "client_credentials"
            }
        )
        response.raise_for_status()
        data = response.json()
        self._access_token = data["access_token"]
        expires_in = data.get("expires_in", 3600)
        self._expires_at = datetime.now() + timedelta(seconds=expires_in - 60)

    def refresh_token(self) -> str:
        self._refresh()
        return self._access_token
