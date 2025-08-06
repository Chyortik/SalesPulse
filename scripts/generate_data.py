"""
Скрипт генерации CSV-выгрузок от касс.
Использует настройки из config/settings.py
Каждый файл — выгрузка с одной кассы: {shop_num}_{cash_num}.csv
"""
import random
import pandas as pd
import sys
from pathlib import Path


# Добавляем корень проекта в sys.path
ROOT_DIR = Path(__file__).parent.parent.resolve()
sys.path.append(str(ROOT_DIR))

# Импортируем настройки целиком
import config.settings as settings


def generate_doc_id(shop_num: int, cash_num: int, seq: int) -> str:
    """
    Генерирует уникальный идентификатор чека.
    Формат задаётся в settings.DOC_ID_FORMAT.
    Пример: 7_3_20250405_0042
    """
    date_str = settings.SALE_DATE.strftime("%Y%m%d")
    return settings.DOC_ID_FORMAT.format(
        shop_num=shop_num,
        cash_num=cash_num,
        date_str=date_str,
        seq=seq
    )


def generate_row(shop_num: int, cash_num: int, doc_id: str) -> dict:
    """
    Генерирует одну строку данных — позицию в чеке.
    """
    category = random.choice(list(settings.ITEMS_BY_CATEGORY.keys()))
    item = random.choice(settings.ITEMS_BY_CATEGORY[category])
    amount = random.randint(settings.MIN_ITEMS_PER_CHECK, settings.MAX_ITEMS_PER_CHECK)
    price = round(random.uniform(settings.PRICE_MIN, settings.PRICE_MAX), 2)

    # Скидка: с вероятностью settings.DISCOUNT_PROBABILITY
    if random.random() < settings.DISCOUNT_PROBABILITY:
        max_discount = price * amount * settings.MAX_DISCOUNT_PCT
        discount = round(random.uniform(0, max_discount), 2)
    else:
        discount = 0.0

    return {
        "doc_id": doc_id,
        "item": item,
        "category": category,
        "amount": amount,
        "price": price,
        "discount": discount,
    }


def generate_check(shop_num: int, cash_num: int, check_seq: int) -> list:
    """
    Генерирует один чек (может содержать несколько позиций).
    """
    doc_id = generate_doc_id(shop_num, cash_num, check_seq)
    num_items = random.randint(settings.MIN_ITEMS_PER_CHECK, settings.MAX_ITEMS_PER_CHECK)
    return [generate_row(shop_num, cash_num, doc_id) for _ in range(num_items)]


def generate_cash_file(shop_num: int, cash_num: int):
    """
    Генерирует CSV-файл для одной кассы.
    Сохраняет в папку из settings.DATA_DIR.
    """
    num_checks = random.randint(settings.MIN_CHECKS_PER_CASH, settings.MAX_CHECKS_PER_CASH)
    rows = []

    for check_seq in range(1, num_checks + 1):
        rows.extend(generate_check(shop_num, cash_num, check_seq))

    df = pd.DataFrame(rows)
    filename = f"{shop_num}_{cash_num}.csv"
    filepath = settings.DATA_DIR / filename

    df.to_csv(filepath, index=False, encoding="utf-8")
    print(f"Сгенерирован файл: {filename} ({len(rows)} строк)")


def main():
    """
    Основная функция: генерация данных для всех магазинов и касс.
    """
    print(f"Генерация данных за {settings.SALE_DATE}...")
    print(f"Количество магазинов: {settings.NUM_SHOPS}")

    for shop_num in range(1, settings.NUM_SHOPS + 1):
        num_cashes = random.randint(settings.MIN_CASH_PER_SHOP, settings.MAX_CASH_PER_SHOP)
        print(f"\nМагазин {shop_num}: {num_cashes} касс(ы)")

        for cash_num in range(1, num_cashes + 1):
            generate_cash_file(shop_num, cash_num)

    print(f"\nГенерация завершена. Файлы сохранены в папку: {settings.DATA_DIR}")


if __name__ == "__main__":
    main()