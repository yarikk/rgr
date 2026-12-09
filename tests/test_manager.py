import pytest
from src.manager import FinanceManager
from src.models import Transaction


@pytest.fixture
def temp_manager(tmp_path):
    test_file = tmp_path / "test_tx.csv"
    return FinanceManager(filepath=str(test_file))


def test_add_and_summary(temp_manager):
    temp_manager.add_transaction(Transaction("2026-12-01", "Дохід", "Зарплата", 10000))
    temp_manager.add_transaction(Transaction("2026-12-02", "Витрата", "Продукти", 1500))
    summary = temp_manager.get_summary()
    assert summary["income"] == 10000.0
    assert summary["expense"] == 1500.0
    assert summary["balance"] == 8500.0


def test_invalid_amount():
    with pytest.raises(ValueError):
        Transaction("2026-12-01", "Витрата", "Продукти", -50)