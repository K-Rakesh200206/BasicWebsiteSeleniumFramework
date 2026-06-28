@echo off
:: 1. Navigate to your project folder
cd C:\Users\RAKESK1\PycharmProjects\OpenCartV1

:: 2. Activate the virtual environment
call .venv\Scripts\activate.bat

:: 3. Run your tests
pytest -v -s testCases\ -m "sanity or regression"

:: 4. Keep the window open after the test finishes
pause