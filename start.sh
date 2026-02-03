#!/bin/bash
# Quick start script for VoiceClone application

echo "🎤 Starting VoiceClone Application"
echo "=================================="

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Creating virtual environment..."
    python3.11 -m venv venv
    source venv/bin/activate
    echo "Installing dependencies..."
    pip install --upgrade pip
    pip install -r requirements.txt
else
    echo "✅ Virtual environment found"
    source venv/bin/activate
fi

# Check if database exists
if [ ! -f "db.sqlite3" ]; then
    echo "📊 Setting up database..."
    python manage.py migrate
    echo ""
    echo "👤 Create a superuser account:"
    python manage.py createsuperuser
fi

# Create media directories
mkdir -p media/reference_audio media/synthesized_audio

# Check GPU
echo ""
echo "🔍 Checking GPU availability..."
python -c "import torch; print('✅ GPU Available:', torch.cuda.is_available()); print('   Device:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU')"

echo ""
echo "🚀 Starting server on http://localhost:8000"
echo "   Press Ctrl+C to stop"
echo ""

# Start server
python manage.py runserver 0.0.0.0:8000
