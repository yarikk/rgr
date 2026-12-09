from dataclasses import dataclass
from datetime import datetime


@dataclass
class Transaction:
    """Модель фінансової транзакції."""
    date: str
    trans_type: str  # 'Дохід' або 'Витрата'
    category: str
    amount: float
    description: str = ""

    def __post_init__(self) -> None:
        if self.amount <= 0:
            raise ValueError("Сума транзакції повинна бути більшою за нуль.")
        if self.trans_type not in ("Дохід", "Витрата"):
            raise ValueError("Тип транзакції має бути 'Дохід' або 'Витрата'.")
        datetime.strptime(self.date, "%Y-%m-%d")

    def to_dict(self) -> dict:
        return {
            "date": self.date,
            "type": self.trans_type,
            "category": self.category,
            "amount": self.amount,
            "description": self.description,
        }