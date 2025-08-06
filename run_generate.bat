@echo off

chcp 65001 > nul

echo [INFO] Запуск генерации данных...
echo.

REM Укажи полный путь к python.exe
C:\Users\...\venv\Scripts\python.exe ^
C:\Users\...\scripts\generate_data.py

if %errorlevel% == 0 (
    echo.
    echo [SUCCESS] Генерация завершена успешно.
) else (
    echo.
    echo [ERROR] Ошибка при выполнении скрипта.
)

echo.

REM Задержка, чтобы увидеть результат (удалить в продакшене)
pause