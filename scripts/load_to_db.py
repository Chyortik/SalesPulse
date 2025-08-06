"""
Скрипт загрузки CSV-выгрузок в PostgreSQL.
Игнорирует лишние файлы. Перемещает обработанные в processed/
"""
import sys
from pathlib import Path

# Добавляем корень проекта в путь для импорта
ROOT_DIR = Path(__file__).parent.parent.resolve()
sys.path.append(str(ROOT_DIR))

import config.settings as settings
import os
import re
import shutil
from datetime import datetime
import pandas as pd
import psycopg2
from psycopg2.extras import execute_batch


# --- Настройки ---
DATA_DIR = settings.DATA_DIR
PROCESSED_DIR = settings.PROCESSED_DIR
SALE_DATE = settings.SALE_DATE

# Регулярное выражение для имён файлов: {shop}_{cash}.csv
FILENAME_PATTERN = re.compile(r"^(\d+)_(\d+)\.csv$")


def get_connection():
    """Создаёт подключение к PostgreSQL."""
    return psycopg2.connect(
        host="localhost",
        port=5432,
        database="retail_sales",
        user="postgres",
        password="postgres"  # ← теперь с паролем
    )


def process_file(filepath: Path):
    """Обрабатывает один CSV-файл и загружает в БД."""
    match = FILENAME_PATTERN.match(filepath.name)
    if not match:
        print(f"Пропущен файл с неправильным именем: {filepath.name}")
        return False

    shop_num = int(match.group(1))
    cash_num = int(match.group(2))

    try:
        # Чтение CSV
        df = pd.read_csv(filepath, encoding="utf-8")

        # Проверка обязательных колонок
        required_cols = {"doc_id", "item", "category", "amount", "price", "discount"}
        if not required_cols.issubset(df.columns):
            print(f"Файл {filepath.name} — не хватает колонок: {required_cols - set(df.columns)}")
            return False

        # Добавляем колонки
        df["shop_num"] = shop_num
        df["cash_num"] = cash_num
        df["sale_date"] = SALE_DATE
        df["load_date"] = datetime.now()

        # Преобразуем в список кортежей
        records = df[
            ["doc_id", "shop_num", "cash_num", "item", "category", "amount", "price", "discount", "sale_date", "load_date"]
        ].values.tolist()

        # Загрузка в БД
        conn = get_connection()
        cursor = conn.cursor()
        insert_query = """
            INSERT INTO sales (doc_id, shop_num, cash_num, item, category, amount, price, discount, sale_date, load_date)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        execute_batch(cursor, insert_query, records)
        conn.commit()
        cursor.close()
        conn.close()

        print(f"Успешно загружено {len(df)} строк из {filepath.name}")

        # Перемещаем файл в processed/
        shutil.move(filepath, PROCESSED_DIR / filepath.name)
        return True

    except Exception as e:
        print(f"Ошибка при обработке {filepath.name}: {e}")
        return False


def main():
    print(f"🔍 Поиск CSV-файлов в папке: {DATA_DIR}")
    csv_files = list(DATA_DIR.glob("*.csv"))
    success_count = 0
    fail_count = 0

    if not csv_files:
        print("Нет CSV-файлов для обработки.")
        return

    for file_path in csv_files:
        if FILENAME_PATTERN.match(file_path.name):
            if process_file(file_path):
                success_count += 1
            else:
                fail_count += 1
        else:
            print(f"Пропущен файл: {file_path.name} (не соответствует формату)")
            fail_count += 1

    print(f"\nЗагрузка завершена: {success_count} файлов успешно, {fail_count} с ошибками.")


if __name__ == "__main__":
    main()
