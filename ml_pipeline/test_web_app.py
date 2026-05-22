#!/usr/bin/env python3
"""
Test script for the COVID Voice Detection Web Application

This script tests the web application endpoints and functionality.
"""

import os
import sys
import requests
import json
import time
from pathlib import Path

def test_health_endpoint():
    """Test the health check endpoint."""
    print("Testing health endpoint...")
    try:
        response = requests.get("http://localhost:5000/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Health check passed: {data}")
            return True
        else:
            print(f"✗ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to web application. Is it running?")
        return False
    except Exception as e:
        print(f"✗ Health check error: {e}")
        return False

def test_model_info():
    """Test the model info endpoint."""
    print("Testing model info endpoint...")
    try:
        response = requests.get("http://localhost:5000/model_info")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Model info retrieved: {data}")
            return True
        else:
            print(f"✗ Model info failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Model info error: {e}")
        return False

def test_main_page():
    """Test the main page loads correctly."""
    print("Testing main page...")
    try:
        response = requests.get("http://localhost:5000/")
        if response.status_code == 200:
            print("✓ Main page loads successfully")
            return True
        else:
            print(f"✗ Main page failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Main page error: {e}")
        return False

def test_analyze_endpoint():
    """Test the analyze endpoint with a dummy request."""
    print("Testing analyze endpoint...")
    try:
        # Test with no file
        response = requests.post("http://localhost:5000/analyze")
        if response.status_code == 400:
            print("✓ Analyze endpoint correctly rejects empty requests")
            return True
        else:
            print(f"✗ Analyze endpoint unexpected response: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Analyze endpoint error: {e}")
        return False

def main():
    """Run all tests."""
    print("COVID Voice Detection Web Application - Test Suite")
    print("=" * 50)
    
    # Check if web app is running
    print("Checking if web application is running...")
    if not test_health_endpoint():
        print("\n❌ Web application is not running or not accessible.")
        print("Please start the web application first:")
        print("  python run_web_app.py")
        return False
    
    print("\n✅ Web application is running!")
    
    # Run tests
    tests = [
        ("Main Page", test_main_page),
        ("Model Info", test_model_info),
        ("Analyze Endpoint", test_analyze_endpoint),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n--- {test_name} ---")
        if test_func():
            passed += 1
        time.sleep(1)  # Brief pause between tests
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Web application is working correctly.")
        print("\nYou can now:")
        print("1. Open http://localhost:5000 in your browser")
        print("2. Upload an audio file or record your voice")
        print("3. Get COVID-19 voice analysis results")
    else:
        print("⚠️  Some tests failed. Please check the web application logs.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
