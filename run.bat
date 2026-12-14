@echo Activating Virtual environment
call ".venv\scripts\activate.bat"

echo Running Pytest...
pytest -v -s -m "sanity" --html ./reports/report.html --browser chrome
pause