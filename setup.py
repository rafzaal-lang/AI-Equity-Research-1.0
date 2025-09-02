#!/usr/bin/env python3
"""
Enhanced AI-Powered Equity Research Platform
Setup and Installation Script
"""

from setuptools import setup, find_packages
import os

# Read README for long description
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="enhanced-equity-research",
    version="1.0.0",
    author="Enhanced Equity Research Team",
    author_email="contact@enhanced-equity-research.com",
    description="AI-powered institutional-grade equity research platform",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/enhanced-equity-research",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Financial and Insurance Industry",
        "Topic :: Office/Business :: Financial :: Investment",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "Framework :: Flask",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.11",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "pytest-asyncio>=0.21.1",
            "black>=23.11.0",
            "flake8>=6.1.0",
            "mypy>=1.7.0",
        ],
        "production": [
            "gunicorn>=21.2.0",
            "redis>=5.0.1",
            "psycopg2-binary>=2.9.9",
        ],
    },
    entry_points={
        "console_scripts": [
            "equity-research=main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["static/*", "templates/*", "*.md", "*.txt", "*.yml", "*.yaml"],
    },
    keywords="equity research, financial analysis, AI, machine learning, investment, stocks, valuation",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/enhanced-equity-research/issues",
        "Source": "https://github.com/yourusername/enhanced-equity-research",
        "Documentation": "https://github.com/yourusername/enhanced-equity-research/wiki",
    },
)

