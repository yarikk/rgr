import time
import numpy as np
import pandas as pd


def generate_big_data(n: int = 50000) -> pd.DataFrame:
    categories = ["Продукти", "Транспорт", "Житло", "Розваги", "Здоров'я"]
    return pd.DataFrame({
        "type": np.random.choice(["Витрата", "Дохід"], size=n),
        "category": np.random.choice(categories, size=n),
        "amount": np.random.uniform(10.0, 5000.0, size=n),
    })


def slow_loop_grouping(df: pd.DataFrame) -> dict:
    """Неоптимізований підхід: перебір рядків через iterrows()."""
    totals = {}
    for _, row in df.iterrows():
        if row["type"] == "Витрата":
            cat = row["category"]
            totals[cat] = totals.get(cat, 0.0) + row["amount"]
    return totals


def fast_pandas_grouping(df: pd.DataFrame) -> dict:
    """Оптимізований підхід: векторизоване групування Pandas."""
    expenses = df[df["type"] == "Витрата"]
    return expenses.groupby("category")["amount"].sum().to_dict()


if __name__ == "__main__":
    data = generate_big_data(50000)

    t0 = time.perf_counter()
    slow_loop_grouping(data)
    t_slow = time.perf_counter() - t0

    t1 = time.perf_counter()
    fast_pandas_grouping(data)
    t_fast = time.perf_counter() - t1

    print(f"Цикл iterrows(): {t_slow:.4f} сек")
    print(f"Pandas groupby(): {t_fast:.4f} сек")
    print(f"Прискорення: у {t_slow / t_fast:.1f} разів")