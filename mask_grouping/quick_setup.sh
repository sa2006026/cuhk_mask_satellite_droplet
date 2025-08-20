#!/bin/bash
# Quick setup script for the reorganized project

echo "🚀 Satellite Droplet - Quick Setup"
echo "=================================="

# Navigate to project directory
cd "$(dirname "$0")"

echo "📁 Project structure:"
echo "   app.py              - Main Flask application"
echo "   start_server.py     - Alternative server starter"
echo "   configs/            - Configuration files"
echo "   scripts/            - Setup and utility scripts"
echo "   benchmarks/         - Performance testing"
echo "   examples/           - Usage examples"
echo "   docs/               - Documentation"
echo ""

# Check if virtual environment exists
if [ ! -d "mask_env" ]; then
    echo "⚠️  Virtual environment not found. Running setup..."
    ./scripts/setup.sh
else
    echo "✅ Virtual environment found"
fi

# Activate environment
echo "🐍 Activating virtual environment..."
source mask_env/bin/activate

echo ""
echo "🎯 Quick commands:"
echo "   python app.py                    # Start main server"
echo "   python start_server.py           # Start alternative server"
echo "   python benchmarks/performance_benchmark.py  # Run benchmarks"
echo "   python examples/run_satellite_analysis.py   # Run example"
echo ""
echo "📖 Documentation: docs/README.md"
echo "🌐 Server will be available at: http://localhost:5003"
echo ""
