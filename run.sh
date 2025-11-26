#!/bin/bash
# Script untuk menjalankan aplikasi dengan Virtual Environment

echo "Starting SiLAKES File Utility API..."
echo ""

# Check if venv exists, create if not
if [ ! -d ".venv" ]; then
    echo "Virtual environment not found. Creating..."
    python3 -m venv .venv
    echo "Installing dependencies..."
    source .venv/bin/activate
    pip install --upgrade pip --quiet
    pip install -r requirements.txt --quiet
    echo "Virtual environment setup complete!"
    echo ""
else
    echo "Activating virtual environment..."
    source .venv/bin/activate
fi

# Load environment variables
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Check if Ghostscript is installed
if ! command -v gs &> /dev/null; then
    echo "WARNING: Ghostscript not found!"
    echo "PDF compression may not work properly."
    echo "Install with: sudo apt-get install ghostscript"
    echo ""
fi

# Create uploads directory
mkdir -p uploads

# Run application
echo "Virtual Environment: ACTIVE"
echo "Server will run on http://0.0.0.0:5050"
echo "Press Ctrl+C to stop"
echo ""

python app.py
