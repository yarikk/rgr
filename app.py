from datetime import date
import streamlit as st
from src.manager import FinanceManager
from src.models import Transaction
from src.visualizer import plot_expenses_pie, plot_income_vs_expense

st.set_page_config(page_title="Personal Finance Manager", layout="wide")
st.title("Система управління особистими фінансами")

manager = FinanceManager()

with st.sidebar:
    st.header("Нова транзакція")
    t_date = st.date_input("Дата", value=date.today())
    t_type = st.selectbox("Тип операції", ["Витрата", "Дохід"])
    categories = (
        ["Продукти", "Транспорт", "Житло", "Розваги", "Здоров'я", "Інше"]
        if t_type == "Витрата"
        else ["Зарплата", "Фріланс", "Подарунки", "Інше"]
    )
    t_category = st.selectbox("Категорія", categories)
    t_amount = st.number_input("Сума (грн)", min_value=0.01, step=10.0)
    t_desc = st.text_input("Коментар")

    if st.button("Додати запис", use_container_width=True):
        try:
            tx = Transaction(
                date=str(t_date),
                trans_type=t_type,
                category=t_category,
                amount=t_amount,
                description=t_desc,
            )
            manager.add_transaction(tx)
            st.success("Транзакцію успішно додано!")
        except ValueError as err:
            st.error(f"Помилка: {err}")

summary = manager.get_summary()
col1, col2, col3 = st.columns(3)
col1.metric("Загальний дохід", f"{summary['income']} грн")
col2.metric("Загальні витрати", f"{summary['expense']} грн")
col3.metric("Поточний баланс", f"{summary['balance']} грн")

st.divider()

chart_col1, chart_col2 = st.columns(2)
with chart_col1:
    st.pyplot(plot_expenses_pie(manager.get_expenses_by_category()))
with chart_col2:
    st.pyplot(plot_income_vs_expense(summary))

st.subheader("Історія транзакцій")
df = manager.load_data()
st.dataframe(df.iloc[::-1], use_container_width=True)