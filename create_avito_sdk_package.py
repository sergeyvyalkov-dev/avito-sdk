#!/usr/bin/env python3
"""
create_avito_sdk_package.py - Создаёт отдельный pip-пакет для Avito SDK
"""

import shutil
from pathlib import Path
from datetime import datetime

# ============================================================
# КОНФИГУРАЦИЯ
# ============================================================

# Где создать библиотеку (текущая папка)
SDK_ROOT = Path.cwd()

# Данные автора
AUTHOR_NAME = "sergeyyvalkov-dev"
AUTHOR_EMAIL = "sergeyyvalkov@gmail.com"
GITHUB_URL = "https://github.com/sergeyyvalkov-dev/avito-sdk"

# ============================================================
# СОЗДАНИЕ СТРУКТУРЫ
# ============================================================

def create_structure():
    """Создаёт структуру папок библиотеки"""
    print(f"\n📁 Создаём структуру в {SDK_ROOT}")
    
    # Создаём структуру
    (SDK_ROOT / "src" / "avito_sdk" / "api").mkdir(parents=True, exist_ok=True)
    (SDK_ROOT / "src" / "avito_sdk" / "models").mkdir(parents=True, exist_ok=True)
    (SDK_ROOT / "tests").mkdir(parents=True, exist_ok=True)
    
    print("   ✅ Структура создана")


def create_init_files():
    """Создаёт __init__.py файлы"""
    
    # Главный __init__.py
    init_content = '''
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
'''
    
    with open(SDK_ROOT / "src" / "avito_sdk" / "__init__.py", "w", encoding='utf-8') as f:
        f.write(init_content)
    
    # API __init__.py
    api_init = '"""API модули Avito SDK"""\n'
    api_init += 'from avito_sdk.api.autoload import AutoloadAPI\n'
    api_init += 'from avito_sdk.api.messenger import MessengerAPI\n'
    api_init += 'from avito_sdk.api.items import ItemsAPI\n'
    api_init += 'from avito_sdk.api.user import UserAPI\n\n'
    api_init += '__all__ = ["AutoloadAPI", "MessengerAPI", "ItemsAPI", "UserAPI"]\n'
    
    with open(SDK_ROOT / "src" / "avito_sdk" / "api" / "__init__.py", "w", encoding='utf-8') as f:
        f.write(api_init)
    
    # Models __init__.py
    models_init = '"""Модели данных Avito SDK"""\n'
    models_init += 'from dataclasses import dataclass\n'
    models_init += 'from typing import Optional\n'
    models_init += 'from datetime import datetime\n\n'
    models_init += '@dataclass\n'
    models_init += 'class Item:\n'
    models_init += '    id: int\n'
    models_init += '    title: str\n'
    models_init += '    price: Optional[int] = None\n'
    models_init += '    status: Optional[str] = None\n'
    models_init += '    url: Optional[str] = None\n\n'
    models_init += '@dataclass\n'
    models_init += 'class Chat:\n'
    models_init += '    id: str\n'
    models_init += '    user_id: int\n'
    models_init += '    user_name: str\n'
    models_init += '    last_message: Optional[str] = None\n'
    models_init += '    unread_count: int = 0\n\n'
    models_init += '@dataclass\n'
    models_init += 'class Message:\n'
    models_init += '    id: str\n'
    models_init += '    chat_id: str\n'
    models_init += '    text: str\n'
    models_init += '    is_from_user: bool\n'
    models_init += '    created_at: datetime\n\n'
    models_init += '@dataclass\n'
    models_init += 'class Balance:\n'
    models_init += '    amount: float\n'
    models_init += '    currency: str = "RUB"\n\n'
    models_init += '__all__ = ["Item", "Chat", "Message", "Balance"]\n'
    
    with open(SDK_ROOT / "src" / "avito_sdk" / "models" / "__init__.py", "w", encoding='utf-8') as f:
        f.write(models_init)


def create_client():
    """Создаёт главный клиент"""
    
    content = '"""\nГлавный клиент Avito SDK\n"""\n\n'
    content += 'import requests\n'
    content += 'from typing import Optional, Dict, Any\n'
    content += 'from avito_sdk.auth import AuthManager\n'
    content += 'from avito_sdk.api import AutoloadAPI, MessengerAPI, ItemsAPI, UserAPI\n\n\n'
    content += 'class AvitoClient:\n'
    content += '    """Клиент для работы с API Avito"""\n\n'
    content += '    BASE_URL = "https://api.avito.ru"\n\n'
    content += '    def __init__(\n'
    content += '        self,\n'
    content += '        client_id: str,\n'
    content += '        client_secret: str,\n'
    content += '        user_id: Optional[int] = None,\n'
    content += '        timeout: int = 30\n'
    content += '    ):\n'
    content += '        self.client_id = client_id\n'
    content += '        self.client_secret = client_secret\n'
    content += '        self.user_id = user_id\n'
    content += '        self.timeout = timeout\n'
    content += '        self._session = None\n\n'
    content += '        self._auth = AuthManager(client_id, client_secret)\n\n'
    content += '        # API модули\n'
    content += '        self.autoload = AutoloadAPI(self)\n'
    content += '        self.messenger = MessengerAPI(self)\n'
    content += '        self.items = ItemsAPI(self)\n'
    content += '        self.user = UserAPI(self)\n\n'
    content += '    @property\n'
    content += '    def session(self) -> requests.Session:\n'
    content += '        if self._session is None:\n'
    content += '            self._session = requests.Session()\n'
    content += '            self._update_headers()\n'
    content += '        return self._session\n\n'
    content += '    def _update_headers(self):\n'
    content += '        token = self._auth.get_access_token()\n'
    content += '        self._session.headers.update({\n'
    content += '            "Authorization": f"Bearer {token}",\n'
    content += '            "Content-Type": "application/json"\n'
    content += '        })\n\n'
    content += '    def _request(self, method: str, path: str, **kwargs) -> Dict[str, Any]:\n'
    content += '        url = f"{self.BASE_URL}{path}"\n'
    content += '        response = self.session.request(method, url, timeout=self.timeout, **kwargs)\n'
    content += '        response.raise_for_status()\n'
    content += '        return response.json() if response.content else {"success": True}\n\n'
    content += '    def get(self, path: str, params: Optional[Dict] = None) -> Dict[str, Any]:\n'
    content += '        return self._request("GET", path, params=params)\n\n'
    content += '    def post(self, path: str, json_data: Optional[Dict] = None) -> Dict[str, Any]:\n'
    content += '        return self._request("POST", path, json=json_data)\n\n'
    content += '    def put(self, path: str, json_data: Optional[Dict] = None) -> Dict[str, Any]:\n'
    content += '        return self._request("PUT", path, json=json_data)\n\n'
    content += '    def delete(self, path: str) -> Dict[str, Any]:\n'
    content += '        return self._request("DELETE", path)\n\n'
    content += '    # Удобные методы\n'
    content += '    def get_balance(self) -> Dict[str, Any]:\n'
    content += '        return self.get("/core/v1/me/balance")\n\n'
    content += '    def get_profile(self) -> Dict[str, Any]:\n'
    content += '        return self.get("/core/v1/me")\n\n'
    content += '    def get_items(self, limit: int = 50, offset: int = 0) -> Dict[str, Any]:\n'
    content += '        return self.get("/core/v1/items", params={"limit": limit, "offset": offset})\n'
    
    with open(SDK_ROOT / "src" / "avito_sdk" / "client.py", "w", encoding='utf-8') as f:
        f.write(content)


def create_auth():
    """Создаёт модуль авторизации"""
    
    content = '"""\nМодуль авторизации Avito SDK\n"""\n\n'
    content += 'import requests\n'
    content += 'from typing import Optional\n'
    content += 'from datetime import datetime, timedelta\n\n\n'
    content += 'class AuthManager:\n'
    content += '    """Управление токенами авторизации"""\n\n'
    content += '    TOKEN_URL = "https://api.avito.ru/token"\n\n'
    content += '    def __init__(self, client_id: str, client_secret: str):\n'
    content += '        self.client_id = client_id\n'
    content += '        self.client_secret = client_secret\n'
    content += '        self._access_token: Optional[str] = None\n'
    content += '        self._expires_at: Optional[datetime] = None\n\n'
    content += '    def get_access_token(self) -> str:\n'
    content += '        if self._is_expired():\n'
    content += '            self._refresh()\n'
    content += '        return self._access_token\n\n'
    content += '    def _is_expired(self) -> bool:\n'
    content += '        if not self._access_token or not self._expires_at:\n'
    content += '            return True\n'
    content += '        return datetime.now() >= self._expires_at\n\n'
    content += '    def _refresh(self):\n'
    content += '        response = requests.post(\n'
    content += '            self.TOKEN_URL,\n'
    content += '            data={\n'
    content += '                "client_id": self.client_id,\n'
    content += '                "client_secret": self.client_secret,\n'
    content += '                "grant_type": "client_credentials"\n'
    content += '            }\n'
    content += '        )\n'
    content += '        response.raise_for_status()\n'
    content += '        data = response.json()\n'
    content += '        self._access_token = data["access_token"]\n'
    content += '        expires_in = data.get("expires_in", 3600)\n'
    content += '        self._expires_at = datetime.now() + timedelta(seconds=expires_in - 60)\n\n'
    content += '    def refresh_token(self) -> str:\n'
    content += '        self._refresh()\n'
    content += '        return self._access_token\n'
    
    with open(SDK_ROOT / "src" / "avito_sdk" / "auth.py", "w", encoding='utf-8') as f:
        f.write(content)


def create_api_modules():
    """Создаёт API модули"""
    
    # Autoload API
    autoload = '"""\nAPI для работы с автозагрузкой Avito\n"""\n\n'
    autoload += 'from typing import Dict, Any\n\n\n'
    autoload += 'class AutoloadAPI:\n'
    autoload += '    def __init__(self, client):\n'
    autoload += '        self.client = client\n\n'
    autoload += '    def get_profile(self) -> Dict[str, Any]:\n'
    autoload += '        return self.client.get("/autoload/v2/profile")\n\n'
    autoload += '    def get_reports(self, per_page: int = 50, page: int = 0) -> Dict[str, Any]:\n'
    autoload += '        return self.client.get("/autoload/v2/reports", params={"per_page": per_page, "page": page})\n\n'
    autoload += '    def get_report_by_id(self, report_id: int) -> Dict[str, Any]:\n'
    autoload += '        return self.client.get(f"/autoload/v3/reports/{report_id}")\n\n'
    autoload += '    def upload(self) -> Dict[str, Any]:\n'
    autoload += '        return self.client.post("/autoload/v1/upload")\n\n'
    autoload += '    def get_category_tree(self) -> Dict[str, Any]:\n'
    autoload += '        return self.client.get("/autoload/v1/user-docs/tree")\n\n'
    autoload += '    def get_category_fields(self, node_slug: str) -> Dict[str, Any]:\n'
    autoload += '        return self.client.get(f"/autoload/v1/user-docs/node/{node_slug}/fields")\n'
    
    with open(SDK_ROOT / "src" / "avito_sdk" / "api" / "autoload.py", "w", encoding='utf-8') as f:
        f.write(autoload)
    
    # Messenger API
    messenger = '"""\nAPI для работы с мессенджером Avito\n"""\n\n'
    messenger += 'from typing import Dict, Any\n\n\n'
    messenger += 'class MessengerAPI:\n'
    messenger += '    def __init__(self, client):\n'
    messenger += '        self.client = client\n\n'
    messenger += '    def get_chats(self, limit: int = 50, offset: int = 0) -> Dict[str, Any]:\n'
    messenger += '        return self.client.get("/messenger/v1/chats", params={"limit": limit, "offset": offset})\n\n'
    messenger += '    def get_messages(self, chat_id: str, limit: int = 50, offset: int = 0) -> Dict[str, Any]:\n'
    messenger += '        return self.client.get(f"/messenger/v1/chats/{chat_id}/messages", params={"limit": limit, "offset": offset})\n\n'
    messenger += '    def send_message(self, chat_id: str, message: str) -> Dict[str, Any]:\n'
    messenger += '        return self.client.post(f"/messenger/v1/chats/{chat_id}/messages", json_data={"message": message})\n'
    
    with open(SDK_ROOT / "src" / "avito_sdk" / "api" / "messenger.py", "w", encoding='utf-8') as f:
        f.write(messenger)
    
    # Items API
    items = '"""\nAPI для работы с объявлениями Avito\n"""\n\n'
    items += 'from typing import Optional, Dict, Any\n\n\n'
    items += 'class ItemsAPI:\n'
    items += '    def __init__(self, client):\n'
    items += '        self.client = client\n\n'
    items += '    def get_items(self, limit: int = 50, offset: int = 0, status: Optional[str] = None) -> Dict[str, Any]:\n'
    items += '        params = {"limit": limit, "offset": offset}\n'
    items += '        if status:\n'
    items += '            params["status"] = status\n'
    items += '        return self.client.get("/core/v1/items", params=params)\n\n'
    items += '    def get_item(self, item_id: int) -> Dict[str, Any]:\n'
    items += '        return self.client.get(f"/core/v1/items/{item_id}")\n\n'
    items += '    def get_stats(self, item_id: int) -> Dict[str, Any]:\n'
    items += '        return self.client.get(f"/core/v1/items/{item_id}/stats")\n\n'
    items += '    def apply_vas(self, item_id: int, vas_type: str) -> Dict[str, Any]:\n'
    items += '        return self.client.post(f"/core/v1/items/{item_id}/vas", json_data={"type": vas_type})\n'
    
    with open(SDK_ROOT / "src" / "avito_sdk" / "api" / "items.py", "w", encoding='utf-8') as f:
        f.write(items)
    
    # User API
    user = '"""\nAPI для работы с пользователем Avito\n"""\n\n'
    user += 'from typing import Dict, Any\n\n\n'
    user += 'class UserAPI:\n'
    user += '    def __init__(self, client):\n'
    user += '        self.client = client\n\n'
    user += '    def get_me(self) -> Dict[str, Any]:\n'
    user += '        return self.client.get("/core/v1/me")\n\n'
    user += '    def get_balance(self) -> Dict[str, Any]:\n'
    user += '        return self.client.get("/core/v1/me/balance")\n\n'
    user += '    def get_operations(self, limit: int = 50, offset: int = 0) -> Dict[str, Any]:\n'
    user += '        return self.client.get("/core/v1/me/operations", params={"limit": limit, "offset": offset})\n'
    
    with open(SDK_ROOT / "src" / "avito_sdk" / "api" / "user.py", "w", encoding='utf-8') as f:
        f.write(user)


def create_setup():
    """Создаёт setup.py для установки через pip"""
    
    content = 'from setuptools import setup, find_packages\n\n'
    content += 'with open("README.md", "r", encoding="utf-8") as fh:\n'
    content += '    long_description = fh.read()\n\n'
    content += 'setup(\n'
    content += '    name="avito-sdk",\n'
    content += '    version="0.1.0",\n'
    content += '    author="' + AUTHOR_NAME + '",\n'
    content += '    author_email="' + AUTHOR_EMAIL + '",\n'
    content += '    description="Python SDK для работы с API Avito",\n'
    content += '    long_description=long_description,\n'
    content += '    long_description_content_type="text/markdown",\n'
    content += '    url="' + GITHUB_URL + '",\n'
    content += '    package_dir={"": "src"},\n'
    content += '    packages=find_packages(where="src"),\n'
    content += '    classifiers=[\n'
    content += '        "Development Status :: 3 - Alpha",\n'
    content += '        "Intended Audience :: Developers",\n'
    content += '        "License :: OSI Approved :: MIT License",\n'
    content += '        "Operating System :: OS Independent",\n'
    content += '        "Programming Language :: Python :: 3",\n'
    content += '        "Programming Language :: Python :: 3.8",\n'
    content += '        "Programming Language :: Python :: 3.9",\n'
    content += '        "Programming Language :: Python :: 3.10",\n'
    content += '        "Programming Language :: Python :: 3.11",\n'
    content += '    ],\n'
    content += '    python_requires=">=3.8",\n'
    content += '    install_requires=[\n'
    content += '        "requests>=2.28.0",\n'
    content += '    ],\n'
    content += '    project_urls={\n'
    content += '        "Bug Reports": "' + GITHUB_URL + '/issues",\n'
    content += '        "Source": "' + GITHUB_URL + '",\n'
    content += '    },\n'
    content += ')\n'
    
    with open(SDK_ROOT / "setup.py", "w", encoding='utf-8') as f:
        f.write(content)


def create_readme():
    """Создаёт README.md"""
    
    content = '# Avito SDK\n\n'
    content += '[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)\n'
    content += '[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)\n\n'
    content += '**Avito SDK** — Python SDK для работы с API Авито.\n\n'
    content += '## 📦 Установка\n\n'
    content += '```bash\n'
    content += 'pip install git+https://github.com/' + AUTHOR_NAME + '/avito-sdk.git\n'
    content += '```\n\n'
    content += '## 🚀 Быстрый старт\n\n'
    content += '```python\n'
    content += 'from avito_sdk import AvitoClient\n\n'
    content += 'client = AvitoClient(\n'
    content += '    client_id="YOUR_CLIENT_ID",\n'
    content += '    client_secret="YOUR_CLIENT_SECRET"\n'
    content += ')\n\n'
    content += 'balance = client.get_balance()\n'
    content += 'print(f"Balance: {balance}")\n'
    content += '```\n\n'
    content += '## 📝 Лицензия\n\n'
    content += 'MIT\n'
    
    with open(SDK_ROOT / "README.md", "w", encoding='utf-8') as f:
        f.write(content)


def create_gitignore():
    """Создаёт .gitignore"""
    
    content = '# Python\n'
    content += '__pycache__/\n'
    content += '*.py[cod]\n'
    content += '*$py.class\n'
    content += '*.so\n'
    content += '.Python\n'
    content += 'build/\n'
    content += 'develop-eggs/\n'
    content += 'dist/\n'
    content += 'downloads/\n'
    content += 'eggs/\n'
    content += '.eggs/\n'
    content += 'lib/\n'
    content += 'lib64/\n'
    content += 'parts/\n'
    content += 'sdist/\n'
    content += 'var/\n'
    content += 'wheels/\n'
    content += '*.egg-info/\n'
    content += '*.egg\n'
    content += '.installed.cfg\n'
    content += '*.egg\n\n'
    content += '# Virtual environments\n'
    content += 'venv/\n'
    content += 'env/\n'
    content += 'ENV/\n'
    content += '.venv\n\n'
    content += '# IDE\n'
    content += '.vscode/\n'
    content += '.idea/\n'
    content += '*.swp\n'
    content += '*.swo\n\n'
    content += '# Testing\n'
    content += '.pytest_cache/\n'
    content += '.coverage\n'
    content += 'htmlcov/\n'
    content += '.tox/\n\n'
    content += '# Logs\n'
    content += '*.log\n\n'
    content += '# Environment\n'
    content += '.env\n'
    content += '.env.local\n\n'
    content += '# OS\n'
    content += '.DS_Store\n'
    content += 'Thumbs.db\n'
    
    with open(SDK_ROOT / ".gitignore", "w", encoding='utf-8') as f:
        f.write(content)


def create_license():
    """Создаёт LICENSE (MIT)"""
    
    content = 'MIT License\n\n'
    content += 'Copyright (c) ' + str(datetime.now().year) + ' ' + AUTHOR_NAME + '\n\n'
    content += 'Permission is hereby granted, free of charge, to any person obtaining a copy\n'
    content += 'of this software and associated documentation files (the "Software"), to deal\n'
    content += 'in the Software without restriction, including without limitation the rights\n'
    content += 'to use, copy, modify, merge, publish, distribute, sublicense, and/or sell\n'
    content += 'copies of the Software, and to permit persons to whom the Software is\n'
    content += 'furnished to do so, subject to the following conditions:\n\n'
    content += 'The above copyright notice and this permission notice shall be included in all\n'
    content += 'copies or substantial portions of the Software.\n\n'
    content += 'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR\n'
    content += 'IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,\n'
    content += 'FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE\n'
    content += 'AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER\n'
    content += 'LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,\n'
    content += 'OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE\n'
    content += 'SOFTWARE.\n'
    
    with open(SDK_ROOT / "LICENSE", "w", encoding='utf-8') as f:
        f.write(content)


def print_result():
    """Выводит результат"""
    
    print("\n" + "=" * 60)
    print("✅ БИБЛИОТЕКА СОЗДАНА!")
    print("=" * 60)
    
    print(f"\n📁 Расположение: {SDK_ROOT}")
    
    print("\n" + "=" * 60)
    print("🚀 СЛЕДУЮЩИЕ ШАГИ")
    print("=" * 60)
    
    steps = f"""
1. ЗАГРУЗИТЬ НА GITHUB:
   cd {SDK_ROOT}
   git init
   git add .
   git commit -m "Initial commit: Avito SDK v0.1.0"
   git remote add origin https://github.com/{AUTHOR_NAME}/avito-sdk.git
   git push -u origin main

2. УСТАНОВИТЬ В БОТА:
   cd F:/YandexDisk/4. IT/BOTS/Local_bot_avito
   venv\\Scripts\\activate
   pip install git+https://github.com/{AUTHOR_NAME}/avito-sdk.git

3. ИСПОЛЬЗОВАТЬ В КОДЕ:
   from avito_sdk import AvitoClient
   
   client = AvitoClient(
       client_id="ваш_client_id",
       client_secret="ваш_client_secret"
   )
   
   balance = client.get_balance()
"""
    print(steps)


# ============================================================
# ЗАПУСК
# ============================================================

def main():
    print("=" * 60)
    print("🏗️  СОЗДАНИЕ AVITO SDK PACKAGE")
    print("=" * 60)
    
    # Создаём структуру
    create_structure()
    
    # Создаём все файлы
    print("\n📝 Создаём файлы...")
    create_init_files()
    create_client()
    create_auth()
    create_api_modules()
    create_setup()
    create_readme()
    create_gitignore()
    create_license()
    
    print("   ✅ Все файлы созданы")
    
    # Выводим результат
    print_result()


if __name__ == "__main__":
    main()