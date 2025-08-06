# SalesPulse — Автоматизация обработки кассовых выгрузок

**SalesPulse** — система автоматизации сбора и загрузки данных о продажах из розничных магазинов.  
Проект имитирует ежедневную генерацию CSV-выгрузок с касс и их автоматическую загрузку в PostgreSQL.

---

## 🎯 Задача
- Генерировать ежедневные CSV-выгрузки от 12 магазинов (2–5 касс).
- Автоматически загружать данные в PostgreSQL.
- Настроить автоматическое выполнение через Windows Task Scheduler.
- Обеспечить устойчивость к "лишним" файлам и дублям.

---

## 🗂️ Структура проекта
SalesPulse/  
├── data/ # Входные CSV-файлы от касс  
├── processed/ # Обработанные файлы (перемещаются сюда)  
├── sql/ # DDL-скрипты для БД  
├── scripts/ # Python-скрипты  
│ ├── generate_data.py # Генерация CSV  
│ └── load_to_db.py # Загрузка в БД  
├── config/ # Конфигурационные файлы  
├── img/ # Скриншоты настройки  
├── requirements.txt # Зависимости Python  
├── run_generate.bat # Запуск генерации  
├── run_load.bat # Запуск загрузки  
└── README.md


## ⚙️ Требования

- **Windows** (для автоматизации)
- **Python 3.9+**
- **PostgreSQLPortable** (или локальный PostgreSQL)
- **DBeaver Community** (для просмотра БД)
- **Виртуальное окружение Python**


## 📦 Установка и настройка (пошагово)

### 1. Клонирование репозитория
### 2. Установка Python и создание виртуального окружения
Убедитесь, что Python установлен:  
```bash
python --version
```
Должно быть: Python 3.9 или выше.
Создайте виртуальное окружение (для Windows):
```bash
python -m venv venv
```
Активируйте окружение:
```cmd
venv\Scripts\activate
```
Установите зависимости:
```bash
pip install -r requirements.txt
```
### 3. Установка PostgreSQLPortable
Скачайте PostgreSQLPortable:
https://github.com/chameleon/postgresql-portable
Распакуйте в папку, например: C:\Tools\PostgreSQLPortable
Откройте командную строку в папке PostgreSQLPortable и выполните:
```cmd
mkdir data
.\pgsql\bin\initdb.exe -D data
```
→ Это создаст и инициализирует кластер БД.
Запустите сервер:
```cmd
.\pgsql\bin\pg_ctl.exe -D data -l logfile.txt start
```
Подключитесь к серверу:
```cmd
.\pgsql\bin\psql.exe -d postgres
```
4. Настройка PostgreSQL: создание пользователя и БД
В консоли psql выполните:
```sql
-- Создаём пользователя postgres (для удобства)
CREATE USER postgres WITH SUPERUSER PASSWORD 'postgres';

-- Создаём БД для продаж
CREATE DATABASE retail_sales OWNER postgres;

-- Выйдите из psql
\q
```
### 5. Установка и подключение DBeaver
Скачайте DBeaver: https://dbeaver.io/download/  
Установите и запустите.  
Создайте новое подключение:  
Тип БД: PostgreSQL  
Хост: localhost  
Порт: 5432  
База данных: retail_sales  
Пользователь: postgres  
Пароль: postgres  
В дополнительных параметрах добавьте sslmode=disable  
Нажмите Тест подключения → должно быть "Успешно".  
### 6. Создание таблицы в БД
В DBeaver откройте SQL-редактор.
Выполните скрипт из файла sql/create_tables.sql:

### 7. Запуск вручную (тест)
* Генерация данных
в вашем редакторе выполните
```cmd
python scripts/generate_data.py
```
В папке data появятся сгенерированные данные
* Загрузка в БД
```cmd
python scripts/load_to_db.py
```
→ Данные загрузятся в PostgreSQL, файлы переместятся в processed/.
### 8. Настройте планировщик Windows
* Задача: Генерация данных
* Задача: Загрузка в БД

🛠️ Возможные проблемы и решения  
| Проблема | Решение |
|----------|---------|
| ModuleNotFoundError: No module named 'config' | Убедитесь, что в скриптах есть sys.path.append(ROOT_DIR)|
| psql: ошибка: подключиться к серверу "localhost" |Убедитесь, что PostgreSQL запущен: pg_ctl start
|Кириллица отображается как "кракозябры" | В .bat добавьте chcp 65001 |
|Ошибка аутентификации в DBeaver|Убедитесь, что пользователь postgres создан и пароль верный|
|Файлы не загружаются|Проверьте, что data/ содержит файлы вида 1_2.csv|



