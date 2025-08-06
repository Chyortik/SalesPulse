@echo off
chcp 65001 > nul

echo [INFO] Запуск загрузки данных в PostgreSQL...
echo.

REM Укажи полный путь к python.exe из виртуального окружения
C:\Users\...\venv\Scripts\python.exe ^
C:\Users\...\scripts\generate_data.py

echo.

if %errorlevel% == 0 (
    echo [SUCCESS] Данные успешно загружены в БД.
) else (
    echo [ERROR] Ошибка при загрузке данных.
)

pause