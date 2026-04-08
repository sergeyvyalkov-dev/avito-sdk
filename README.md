# Avito SDK

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**Avito SDK** — Python SDK для работы с API Авито.

## 📦 Установка

```bash
pip install git+https://github.com/sergeyyvalkov-dev/avito-sdk.git
```

## 🚀 Быстрый старт

```python
from avito_sdk import AvitoClient

client = AvitoClient(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET"
)

balance = client.get_balance()
print(f"Balance: {balance}")
```

## 📝 Лицензия

MIT
