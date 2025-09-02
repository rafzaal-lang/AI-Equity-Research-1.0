#!/usr/bin/env python3
"""
Enhanced AI-Powered Equity Research Platform
Complete Version with All Functionalities

Main application entry point with robust error handling and feature detection
"""

import os
import sys
import logging
from datetime import datetime
from flask import Flask, render_template, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

# Try to import enhanced routes, fallback to basic if not available
try:
    from routes.enhanced_equity_research import equity_research_bp
    ENHANCED_ROUTES = True
    print("✅ Enhanced routes loaded - All functionalities available")
except ImportError:
    try:
        from routes.equity_research import equity_research_bp
        ENHANCED_ROUTES = False
        print("⚠️  Basic routes loaded - Some advanced features may be limited")
    except ImportError:
        print("❌ No equity research routes found")
        sys.exit(1)

# Try to import optional features
try:
    from services.enhanced_report_generator import enhanced_report_generator
    PDF_REPORTS_AVAILABLE = True
    print("✅ Enhanced PDF report generation available")
except ImportError:
    PDF_REPORTS_AVAILABLE = False
    print("⚠️  PDF report generation limited - install reportlab for full functionality")

try:
    import matplotlib
    matplotlib.use('Agg')  # Use non-interactive backend
    VISUALIZATION_AVAILABLE = True
    print("✅ Data visualization available")
except ImportError:
    VISUALIZATION_AVAILABLE = False
    print("⚠️  Data visualization limited - install matplotlib for charts")

# Database models
try:
    from models.equity_models import db
    DATABASE_AVAILABLE = True
except ImportError:
    DATABASE_AVAILABLE = False
    print("⚠️  Database models not available - using in-memory storage")


def create_app():
    """Create and configure the Flask application"""
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///database/equity_research.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
    
    # Logging configuration
    log_level = os.environ.get('LOG_LEVEL', 'INFO').upper()
    logging.basicConfig(
        level=getattr(logging, log_level),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('logs/equity_research.log'),
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    # Ensure logs directory exists
    os.makedirs('logs', exist_ok=True)
    os.makedirs('reports', exist_ok=True)
    os.makedirs('database', exist_ok=True)
    
    # Enable CORS
    CORS(app, origins=os.environ.get('CORS_ORIGINS', '*').split(','))
    
    # Initialize database if available
    if DATABASE_AVAILABLE:
        db.init_app(app)
        with app.app_context():
            try:
                db.create_all()
                app.logger.info("Database initialized successfully")
            except Exception as e:
                app.logger.warning(f"Database initialization failed: {e}")
    
    # Register blueprints
    app.register_blueprint(equity_research_bp)
    
    # Main routes
    @app.route('/')
    def index():
        """Main dashboard"""
        try:
            return app.send_static_file('index.html')
        except Exception:
            return """
            <!DOCTYPE html>
            <html>
            <head>
                <title>Enhanced AI Equity Research Platform</title>
                <style>
                    body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
                    .container { max-width: 800px; margin: 0 auto; background: white; padding: 40px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                    .header { text-align: center; color: #333; margin-bottom: 30px; }
                    .feature { background: #e8f4fd; padding: 15px; margin: 10px 0; border-radius: 5px; }
                    .api-link { background: #007cba; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; display: inline-block; margin: 5px; }
                    .status { color: #28a745; font-weight: bold; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h1>🚀 Enhanced AI-Powered Equity Research Platform</h1>
                        <p class="status">✅ Platform is running successfully!</p>
                    </div>
                    
                    <div class="feature">
                        <h3>🤖 AI-Powered Analysis</h3>
                        <p>Get institutional-grade equity research using multiple AI providers (Manus, OpenAI, Anthropic, Google)</p>
                    </div>
                    
                    <div class="feature">
                        <h3>⚡ Quick Analysis</h3>
                        <p>30-second basic analysis with financial health scoring and investment recommendations</p>
                    </div>
                    
                    <div class="feature">
                        <h3>📊 Comprehensive Reports</h3>
                        <p>Professional PDF, HTML, and JSON reports with advanced data visualization</p>
                    </div>
                    
                    <div class="feature">
                        <h3>💎 Premium Data Sources</h3>
                        <p>Integration with Alpha Vantage, FRED, Polygon, News API for institutional-grade data</p>
                    </div>
                    
                    <h3>🔗 API Endpoints</h3>
                    <a href="/api/equity/health" class="api-link">Health Check</a>
                    <a href="/api/equity/llm-providers" class="api-link">AI Providers</a>
                    <a href="/api/equity/quick-analysis/AAPL" class="api-link">Quick Analysis (AAPL)</a>
                    <a href="/static/demo.html" class="api-link">Interactive Demo</a>
                    
                    <h3>📚 Documentation</h3>
                    <p>For complete API documentation and usage examples, see the README.md file in your project directory.</p>
                    
                    <h3>🔑 Getting Started</h3>
                    <p>1. Try the <strong>Quick Analysis</strong> with any stock ticker (works immediately)</p>
                    <p>2. For <strong>Full AI Analysis</strong>, get an API key from Manus AI, OpenAI, Anthropic, or Google</p>
                    <p>3. Use the <strong>Interactive Demo</strong> to test all features</p>
                </div>
            </body>
            </html>
            """
    
    @app.route('/status')
    def status():
        """System status endpoint"""
        return jsonify({
            'status': 'healthy',
            'platform': 'Enhanced AI-Powered Equity Research Platform',
            'version': '1.0.0',
            'features': {
                'enhanced_routes': ENHANCED_ROUTES,
                'pdf_reports': PDF_REPORTS_AVAILABLE,
                'data_visualization': VISUALIZATION_AVAILABLE,
                'database': DATABASE_AVAILABLE,
                'quick_analysis': True,
                'full_ai_analysis': True,
                'multi_llm_support': True
            },
            'endpoints': {
                'health_check': '/api/equity/health',
                'quick_analysis': '/api/equity/quick-analysis/<ticker>',
                'full_analysis': '/api/equity/full-analysis/<ticker>',
                'generate_report': '/api/equity/generate-report/<ticker>',
                'llm_providers': '/api/equity/llm-providers',
                'interactive_demo': '/static/demo.html'
            },
            'timestamp': datetime.now().isoformat()
        })
    
    @app.route('/demo')
    def demo_redirect():
        """Redirect to demo page"""
        return app.send_static_file('demo.html')
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'status': 'error',
            'message': 'Page not found',
            'available_pages': ['/', '/status', '/demo', '/static/demo.html'],
            'api_endpoints': ['/api/equity/health', '/api/equity/llm-providers']
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        app.logger.error(f"Internal server error: {error}")
        return jsonify({
            'status': 'error',
            'message': 'Internal server error',
            'timestamp': datetime.now().isoformat()
        }), 500
    
    return app


def main():
    """Main entry point"""
    print("🚀 Enhanced AI-Powered Equity Research Platform")
    print("=" * 50)
    
    # Feature detection
    print("\n📋 Feature Detection:")
    print(f"✅ Enhanced Routes: {'Yes' if ENHANCED_ROUTES else 'Limited'}")
    print(f"✅ PDF Reports: {'Yes' if PDF_REPORTS_AVAILABLE else 'Limited'}")
    print(f"✅ Data Visualization: {'Yes' if VISUALIZATION_AVAILABLE else 'Limited'}")
    print(f"✅ Database: {'Yes' if DATABASE_AVAILABLE else 'In-Memory'}")
    
    # Create Flask app
    app = create_app()
    
    # Configuration info
    print("\n🌐 Server Configuration:")
    print(f"Host: 0.0.0.0")
    print(f"Port: 5000")
    print(f"Debug: {os.environ.get('FLASK_DEBUG', 'False') == 'True'}")
    
    print("\n🔗 Access URLs:")
    print("Main Dashboard: http://localhost:5000")
    print("Interactive Demo: http://localhost:5000/static/demo.html")
    print("API Health Check: http://localhost:5000/api/equity/health")
    print("System Status: http://localhost:5000/status")
    
    print("\n🔑 API Keys Configuration:")
    print("Users can configure API keys through the web interface")
    print("Supported AI providers: Manus AI, OpenAI, Anthropic, Google")
    
    print("\n🚀 Starting server...")
    print("Press Ctrl+C to stop")
    print("=" * 50)
    
    try:
        # Run the application
        app.run(
            host='0.0.0.0',
            port=int(os.environ.get('PORT', 5000)),
            debug=os.environ.get('FLASK_DEBUG', 'False') == 'True',
            threaded=True
        )
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down Enhanced AI-Powered Equity Research Platform")
        print("Thank you for using our platform!")
    except Exception as e:
        print(f"\n❌ Failed to start server: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()

