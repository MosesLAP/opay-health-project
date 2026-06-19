#!/bin/bash

# MediCheck Quick Start Script for Mac/Linux
# This script sets up and runs the MediCheck app

echo ""
echo "========================================"
echo "  MediCheck - Healthcare AI App"
echo "  Quick Start for Mac/Linux"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo ""
    echo "Please install Python from: https://www.python.org/downloads/"
    echo ""
    echo "Or use Homebrew (Mac):"
    echo "  brew install python3"
    echo ""
    echo "Or use apt (Linux):"
    echo "  sudo apt-get install python3 python3-pip"
    echo ""
    exit 1
fi

echo "[1/4] Python found ✓"
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "[2/4] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment"
        exit 1
    fi
    echo "Virtual environment created ✓"
else
    echo "[2/4] Virtual environment already exists ✓"
fi

echo ""

# Activate virtual environment
echo "[3/4] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi
echo "Virtual environment activated ✓"

echo ""

# Install dependencies
echo "[4/4] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "Dependencies installed ✓"

echo ""
echo "========================================"
echo "   Setup Complete!"
echo "========================================"
echo ""
echo "Starting MediCheck application..."
echo ""
echo "Your browser should open automatically."
echo "If not, visit: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the app"
echo ""

# Run the app
streamlit run app.py
