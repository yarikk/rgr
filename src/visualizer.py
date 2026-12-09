import matplotlib.pyplot as plt
import pandas as pd


def plot_expenses_pie(category_series: pd.Series):
    """Будує кругову діаграму витрат за категоріями."""
    fig, ax = plt.subplots(figsize=(6, 4))
    if category_series.empty:
        ax.text(0.5, 0.5, "Немає даних про витрати", ha="center", va="center")
        ax.axis("off")
        return fig

    ax.pie(
        category_series.values,
        labels=category_series.index,
        autopct="%1.1f%%",
        startangle=140,
    )
    ax.set_title("Структура витрат за категоріями")
    return fig


def plot_income_vs_expense(summary: dict):
    """Будує стовпчикову діаграму порівняння доходів та витрат."""
    fig, ax = plt.subplots(figsize=(6, 4))
    labels = ["Доходи", "Витрати"]
    values = [summary["income"], summary["expense"]]
    colors = ["#2ecc71", "#e74c3c"]

    ax.bar(labels, values, color=colors, width=0.5)
    ax.set_ylabel("Сума (грн)")
    ax.set_title("Порівняння доходів та витрат")
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    return fig