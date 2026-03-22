#!/bin/bash

# QuantumVault and Foundry Independent Deployment Script
# This script deploys both systems separately as requested

echo "🚀 Starting Independent QuantumVault and Foundry Systems..."

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is required but not installed. Please install Python 3.8+"
    exit 1
fi

# Set working directory
cd "d:/Risk Management"

echo "📁 Working directory: $(pwd)"

# Install Python dependencies if needed
echo "📚 Installing Python dependencies..."
python3 -m pip install streamlit plotly pandas numpy requests

# Start QuantumVault Dashboard on port 8502
echo "🔮 Starting QuantumVault Dashboard on port 8502..."
python3 -m streamlit run quantumvault_dashboard.py --server.port 8502 --server.address 0.0.0.0 &
QUANTUMVAULT_PID=$!
echo "✅ QuantumVault Dashboard started with PID: $QUANTUMVAULT_PID"

# Wait a moment for QuantumVault to start
sleep 5

# Start Foundry Dashboard on port 8500
echo "🏭 Starting Foundry Dashboard on port 8500..."
python3 -m streamlit run foundry_dashboard.py --server.port 8500 --server.address 0.0.0.0 &
FOUNDRY_PID=$!
echo "✅ Foundry Dashboard started with PID: $FOUNDRY_PID"

echo ""
echo "✅ Deployment Complete!"
echo ""
echo "🌐 Independent System URLs:"
echo "   🔮 QuantumVault Dashboard: http://localhost:8502"
echo "   🏭 Foundry Dashboard:     http://localhost:8500"
echo "   🔧 QuantumVault API:      http://localhost:8000"
echo ""
echo "📋 Process IDs:"
echo "   QuantumVault: $QUANTUMVAULT_PID"
echo "   Foundry:      $FOUNDRY_PID"
echo ""
echo "🎯 Both systems are now running independently:"
echo "   • QuantumVault provides quantum security metrics and QKD data"
echo "   • Foundry provides enterprise risk analysis and HNDL exposure"
echo "   • Each system operates separately with its own data sources"
echo ""
echo "📝 To stop the systems, run:"
echo "   kill $QUANTUMVAULT_PID $FOUNDRY_PID"
echo ""
echo "🔄 Systems are running independently with auto-refresh"
echo "   Press Ctrl+C to stop monitoring"

# Keep script running and monitor processes
trap "kill $QUANTUMVAULT_PID $FOUNDRY_PID 2>/dev/null; exit" INT TERM

while true; do
    if ! kill -0 $QUANTUMVAULT_PID 2>/dev/null; then
        echo "❌ QuantumVault Dashboard stopped unexpectedly"
        break
    fi
    if ! kill -0 $FOUNDRY_PID 2>/dev/null; then
        echo "❌ Foundry Dashboard stopped unexpectedly"
        break
    fi
    echo "🟢 Both systems are running independently..."
    sleep 15
done