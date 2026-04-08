"""
Главный клиент Avito SDK
"""

import requests
from typing import Optional, Dict, Any
from avito_sdk.auth import AuthManager
from avito_sdk.api import AutoloadAPI, MessengerAPI, ItemsAPI, UserAPI


class AvitoClient:
    """Клиент для работы с API Avito"""

    BASE_URL = "https://api.avito.ru"

    def __init__(
        self,
        client_id: str,
        client_secret: str,
        user_id: Optional[int] = None,
        timeout: int = 30
    ):
        self.client_id = client_id
        self.client_secret = client_secret
        self.user_id = user_id
        self.timeout = timeout
        self._session = None

        self._auth = AuthManager(client_id, client_secret)

        # API модули
        self.autoload = AutoloadAPI(self)
        self.messenger = MessengerAPI(self)
        self.items = ItemsAPI(self)
        self.user = UserAPI(self)

    @property
    def session(self) -> requests.Session:
        if self._session is None:
            self._session = requests.Session()
            self._update_headers()
        return self._session

    def _update_headers(self):
        token = self._auth.get_access_token()
        self._session.headers.update({
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        })

    def _request(self, method: str, path: str, **kwargs) -> Dict[str, Any]:
        url = f"{self.BASE_URL}{path}"
        response = self.session.request(method, url, timeout=self.timeout, **kwargs)
        response.raise_for_status()
        return response.json() if response.content else {"success": True}

    def get(self, path: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        return self._request("GET", path, params=params)

    def post(self, path: str, json_data: Optional[Dict] = None) -> Dict[str, Any]:
        return self._request("POST", path, json=json_data)

    def put(self, path: str, json_data: Optional[Dict] = None) -> Dict[str, Any]:
        return self._request("PUT", path, json=json_data)

    def delete(self, path: str) -> Dict[str, Any]:
        return self._request("DELETE", path)

    # Удобные методы
    def get_balance(self) -> Dict[str, Any]:
        return self.get("/core/v1/me/balance")

    def get_profile(self) -> Dict[str, Any]:
        return self.get("/core/v1/me")

    def get_items(self, limit: int = 50, offset: int = 0) -> Dict[str, Any]:
        return self.get("/core/v1/items", params={"limit": limit, "offset": offset})
