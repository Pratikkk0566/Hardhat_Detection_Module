@echo off
echo ================================================
echo   Safety Detection Web App - Starting...
echo ================================================
echo.
echo Opening web browser at http://localhost:8501
echo Press Ctrl+C to stop the server
echo.
echo ================================================
echo.

REM Skip email prompt by piping empty input
echo. | streamlit run YOLO_1.py --server.headless true
