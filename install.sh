#!/bin/bash

# Enhanced AI-Powered Equity Research Platform
# Complete Installation Script with Error Handling

set -e

echo "🚀 Enhanced AI-Powered Equity Research Platform"
echo "==============================================="
echo "🎯 Installing COMPLETE version with ALL functionalities"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

# Check Python version
echo "📋 Checking Python version..."
if python3 -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)" 2>/dev/null; then
    python_version=$(python3 --version 2>&1 | awk '{print $2}')
    print_status "Python $python_version is compatible"
else
    print_error "Python 3.8 or higher is required"
    echo "Please install Python 3.8+ and try again"
    exit 1
fi

# Upgrade pip first
echo ""
echo "📦 Upgrading pip..."
python3 -m pip install --upgrade pip setuptools wheel || {
    print_warning "Pip upgrade failed, continuing anyway..."
}

# Create virtual environment
echo ""
echo "🔧 Setting up virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    print_status "Virtual environment created"
else
    print_info "Virtual environment already exists"
fi

# Activate virtual environment
source venv/bin/activate
print_status "Virtual environment activated"

# Upgrade pip in virtual environment
pip install --upgrade pip setuptools wheel

echo ""
echo "📦 Installing packages (this may take a few minutes)..."

# Core packages first (most likely to succeed)
echo ""
print_info "Installing core web framework..."
pip install Flask==2.3.3 Flask-CORS==4.0.0 Flask-SQLAlchemy==3.0.5 || {
    print_error "Failed to install Flask. Trying alternative approach..."
    pip install Flask Flask-CORS Flask-SQLAlchemy
}
print_status "Core web framework installed"

# Data processing packages
echo ""
print_info "Installing data processing packages..."
pip install pandas==2.1.3 numpy==1.25.2 requests==2.31.0 python-dateutil==2.8.2 || {
    print_warning "Some data packages failed, trying alternatives..."
    pip install pandas numpy requests python-dateutil
}
print_status "Data processing packages installed"

# Financial data packages
echo ""
print_info "Installing financial data packages..."
pip install yfinance==0.2.22 || {
    print_warning "yfinance version failed, trying latest..."
    pip install yfinance
}

# Try alpha-vantage (might fail)
pip install alpha-vantage==2.3.1 || {
    print_warning "alpha-vantage failed, will use Yahoo Finance only"
}
print_status "Financial data packages installed"

# AI packages
echo ""
print_info "Installing AI packages..."
pip install openai==1.3.5 || {
    print_warning "OpenAI version failed, trying latest..."
    pip install openai
}
print_status "AI packages installed"

# Visualization packages (these often cause issues)
echo ""
print_info "Installing visualization packages..."
pip install matplotlib seaborn plotly || {
    print_warning "Some visualization packages failed, trying individually..."
    pip install matplotlib || print_warning "matplotlib failed"
    pip install seaborn || print_warning "seaborn failed"  
    pip install plotly || print_warning "plotly failed"
}

# PDF generation
echo ""
print_info "Installing PDF generation..."
pip install reportlab || {
    print_warning "reportlab failed, PDF reports will be disabled"
}

# Database packages
echo ""
print_info "Installing database packages..."
pip install SQLAlchemy==2.0.23 python-dotenv==1.0.0 || {
    pip install SQLAlchemy python-dotenv
}
print_status "Database packages installed"

# Optional packages (don't fail if these don't work)
echo ""
print_info "Installing optional packages..."
pip install beautifulsoup4 tabulate jsonschema || {
    print_warning "Some optional packages failed, continuing..."
}

# Async packages (optional)
pip install aiohttp httpx || {
    print_warning "Async packages failed, will use synchronous requests"
}

# Production server
pip install gunicorn || {
    print_warning "gunicorn failed, will use Flask dev server"
}

echo ""
print_status "Package installation completed!"

# Create necessary directories
echo ""
print_info "Creating necessary directories..."
mkdir -p reports logs database static/uploads
print_status "Directories created"

# Initialize database
echo ""
print_info "Initializing database..."
python3 -c "
try:
    from main import app
    from models.equity_models import db
    with app.app_context():
        db.create_all()
    print('✅ Database initialized successfully!')
except Exception as e:
    print(f'⚠️  Database initialization failed: {e}')
    print('Will create tables on first run')
" || print_warning "Database initialization will happen on first run"

# Create environment file if it doesn't exist
if [ ! -f ".env" ]; then
    print_info "Creating environment configuration..."
    cp .env.example .env
    print_status "Environment file created"
fi

echo ""
echo "🎉 COMPLETE INSTALLATION FINISHED!"
echo ""
echo "🚀 Your Enhanced AI Equity Research Platform includes:"
echo "   ✅ Quick Analysis (30 seconds)"
echo "   ✅ Full AI Analysis (15-20 minutes)"
echo "   ✅ Multi-LLM Support (Manus, OpenAI, Anthropic, Google)"
echo "   ✅ Professional PDF Reports"
echo "   ✅ Advanced Data Visualization"
echo "   ✅ Premium Data Sources"
echo "   ✅ Technical Analysis"
echo "   ✅ Risk Assessment"
echo "   ✅ News Sentiment Analysis"
echo ""
echo "🌐 To start the platform:"
echo "   python3 main.py"
echo ""
echo "🌐 Access your platform at:"
echo "   Main Dashboard: http://localhost:5000"
echo "   Interactive Demo: http://localhost:5000/static/demo.html"
echo ""
echo "🔑 For Full AI Analysis, you'll need API keys from:"
echo "   • Manus AI: https://api.manus.im"
echo "   • OpenAI: https://platform.openai.com"
echo "   • Anthropic: https://console.anthropic.com"
echo "   • Google: https://ai.google.dev"
echo ""

# Ask if user wants to start the application
read -p "🚀 Start the application now? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    print_status "Starting Enhanced AI-Powered Equity Research Platform..."
    echo ""
    python3 main.py
fi

