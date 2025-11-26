#!/bin/bash
# Script untuk mengaktifkan virtual environment

if [ ! -d ".venv" ]; then
    echo "Virtual environment not found!"
    echo "Please run: python3 -m venv .venv"
    exit 1
fi

echo "Activating virtual environment..."
source .venv/bin/activate

echo ""
echo "Virtual environment activated!"
echo "To deactivate, type: deactivate"
echo ""
