@echo off
REM QuantumVault and Foundry Independent Deployment Script for Windows
REM This script deploys both systems separately as requested

echo 🚀 Starting Independent QuantumVault and Foundry Systems...

REM Set working directory
cd /d "d:\Risk Management"

echo 📁 Working directory: %cd%

REM Install Python dependencies if needed
echo 📚 Installing Python dependencies...
python -m pip install streamlit plotly pandas numpy requests

REM Start QuantumVault Dashboard on port 8502
echo 🔮 Starting QuantumVault Dashboard on port 8502...
start "QuantumVault Dashboard" cmd /k "python -m streamlit run quantumvault_dashboard.py --server.port 8502 --server.address 0.0.0.0"
timeout /t 5 /nobreak >nul

REM Start Foundry Dashboard on port 8500
echo 🏭 Starting Foundry Dashboard on port 8500...
start "Foundry Dashboard" cmd /k "python -m streamlit run foundry_dashboard.py --server.port 8500 --server.address 0.0.0.0"
timeout /t 5 /nobreak >nul

echo.
echo ✅ Deployment Complete!
echo.
echo 🌐 Independent System URLs:
echo    🔮 QuantumVault Dashboard: http://localhost:8502
echo    🏭 Foundry Dashboard:     http://localhost:8500
echo    🔧 QuantumVault API:      http://localhost:8000
echo.
echo 📋 Both systems are now running independently:
echo    • QuantumVault provides quantum security metrics and QKD data
echo    • Foundry provides enterprise risk analysis and HNDL exposure
echo    • Each system operates separately with its own data sources
echo.
echo 📝 To stop the systems, close the command windows or use Task Manager
echo.
echo 🔄 Systems are running independently with auto-refresh
echo    Press any key to exit this monitoring script...
pause >nul