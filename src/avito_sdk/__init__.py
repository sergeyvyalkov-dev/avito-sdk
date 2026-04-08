
"""
Avito SDK - Python библиотека для работы с API Avito

Установка:
    pip install git+https://github.com/sergeyyvalkov-dev/avito-sdk.git

Пример использования:
    from avito_sdk import AvitoClient
    
    client = AvitoClient(
        client_id="your_client_id",
        client_secret="your_client_secret"
    )
    
    balance = client.get_balance()
    items = client.items.get_items()
"""

__version__ = "0.1.0"
__author__ = "sergeyyvalkov-dev"
__all__ = ["AvitoClient", "AuthManager"]

from avito_sdk.client import AvitoClient
from avito_sdk.auth import AuthManager
