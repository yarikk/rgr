import os
import pandas as pd
from src.models import Transaction


class FinanceManager:
    """Клас для управління фінансовими даними та аналітики."""

    COLUMNS = ["date", "type", "category", "amount", "description"]

    def __init__(self, filepath: str = "data/transactions.csv") -> None:
        self.filepath = filepath
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
        if not os.path.exists(self.filepath):
            pd.DataFrame(columns=self.COLUMNS).to_csv(self.filepath, index=False)

    def load_data(self) -> pd.DataFrame:
        """Завантажує транзакції з CSV-файлу."""
        df = pd.read_csv(self.filepath)
        if df.empty:
            return df
        df["amount"] = df["amount"].astype(float)
        return df

    def add_transaction(self, transaction: Transaction) -> None:
        """Додає нову транзакцію до сховища."""
        df = self.load_data()
        new_row = pd.DataFrame([transaction.to_dict()])
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv(self.filepath, index=False)

    def get_summary(self) -> dict:
        """Розраховує загальний дохід, витрати та поточний баланс."""
        df = self.load_data()
        if df.empty:
            return {"income": 0.0, "expense": 0.0, "balance": 0.0}

        income = df[df["type"] == "Дохід"]["amount"].sum()
        expense = df[df["type"] == "Витрата"]["amount"].sum()
        return {
            "income": round(float(income), 2),
            "expense": round(float(expense), 2),
            "balance": round(float(income - expense), 2),
        }

    def get_expenses_by_category(self) -> pd.Series:
        """Групує витрати за категоріями (векторизований підхід Pandas)."""
        df = self.load_data()
        expenses = df[df["type"] == "Витрата"]
        if expenses.empty:
            return pd.Series(dtype=float)
        return expenses.groupby("category")["amount"].sum().sort_values(ascending=False)