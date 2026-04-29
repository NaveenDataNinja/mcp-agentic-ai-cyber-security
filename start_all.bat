@echo off
echo =====================================
echo   Starting Agentic AI System
echo =====================================

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Start services in background (no extra terminals)

start /B uvicorn mcp_tools.log_server:app --port 8002 --reload
start /B uvicorn agents.collector_agent:app --port 8001 --reload
start /B uvicorn agents.analyzer_agent:app --port 8003 --reload
start /B uvicorn agents.alert_server:app --port 8004 --reload
start /B uvicorn agents.forensics_server:app --port 8005 --reload
start /B python agents/orchestrator/main.py
start /B uvicorn agents.ui_server:app --port 8010 --reload

REM Open dashboard in browser
start "" http://127.0.0.1:8010

echo.
echo All services started successfully.
pause
