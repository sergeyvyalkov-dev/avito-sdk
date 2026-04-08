"""Модели данных Avito SDK"""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class Item:
    id: int
    title: str
    price: Optional[int] = None
    status: Optional[str] = None
    url: Optional[str] = None

@dataclass
class Chat:
    id: str
    user_id: int
    user_name: str
    last_message: Optional[str] = None
    unread_count: int = 0

@dataclass
class Message:
    id: str
    chat_id: str
    text: str
    is_from_user: bool
    created_at: datetime

@dataclass
class Balance:
    amount: float
    currency: str = "RUB"

__all__ = ["Item", "Chat", "Message", "Balance"]
