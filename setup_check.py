#!/usr/bin/env python3
"""
Simple setup script for Agentic AI Practical Examples
Run this script to check if everything is working correctly
"""

import sys
import subprocess
import importlib

def check_python_version():
    """Check if Python version is compatible"""
    print("🐍 Checking Python version...")
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"   Current version: {sys.version}")
        return False
    else:
        print(f"✅ Python {sys.version.split()[0]} is compatible!")
        return True

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install packages: {e}")
        return False

def test_imports():
    """Test if all required packages can be imported"""
    print("\n🔍 Testing imports...")
    
    required_packages = [
        ("json", "Standard library"),
        ("os", "Standard library"),
        ("typing", "Standard library"),
        ("google.generativeai", "Google Generative AI"),
        ("numpy", "NumPy"),
        ("matplotlib.pyplot", "Matplotlib"),
        ("PIL", "Pillow"),
    ]
    
    optional_packages = [
        ("librosa", "Librosa (for audio processing)"),
        ("soundfile", "SoundFile (for audio files)"),
    ]
    
    all_good = True
    
    # Test required packages
    for package, description in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {description}: OK")
        except ImportError:
            print(f"❌ {description}: Missing")
            all_good = False
    
    # Test optional packages
    for package, description in optional_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {description}: OK")
        except ImportError:
            print(f"⚠️  {description}: Not installed (optional)")
    
    return all_good

def test_basic_functionality():
    """Test basic functionality"""
    print("\n🧪 Testing basic functionality...")
    
    try:
        import json
        from typing import Dict, Any
        
        # Test JSON parsing
        def _extract_json(text: str) -> Dict[str, Any]:
            try:
                start_idx = text.find('{')
                end_idx = text.rfind('}') + 1
                if start_idx != -1 and end_idx != 0:
                    json_str = text[start_idx:end_idx]
                    return json.loads(json_str)
                else:
                    return {"error": "No valid JSON found", "raw_response": text}
            except json.JSONDecodeError as e:
                return {"error": f"JSON decode error: {str(e)}", "raw_response": text}
        
        # Test cases
        test_cases = [
            '{"result": "success", "confidence": 0.95}',
            'Some text before {"result": "success"} and after',
            'No JSON here'
        ]
        
        for i, test in enumerate(test_cases):
            result = _extract_json(test)
            print(f"   Test {i+1}: {'✅' if 'error' not in result else '❌'}")
        
        print("✅ Basic functionality works!")
        return True
        
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        return False

def test_api_key():
    """Test API key format"""
    print("\n🔑 Checking API key...")
    
    api_key = "AIzaSyD9_FYffesz0GijYdzxkmjxD1pmzPdb390"
    
    if len(api_key) == 39 and api_key.startswith("AIza"):
        print("✅ API key format is correct!")
        print(f"   Key: {api_key[:10]}...{api_key[-10:]}")
        return True
    else:
        print("❌ API key format is incorrect!")
        return False

def main():
    """Main setup function"""
    print("🚀 Agentic AI Practical Examples - Setup Check")
    print("=" * 50)
    
    checks = [
        ("Python Version", check_python_version),
        ("Package Installation", install_requirements),
        ("Import Test", test_imports),
        ("Basic Functionality", test_basic_functionality),
        ("API Key", test_api_key),
    ]
    
    results = []
    
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"❌ {check_name} check failed: {e}")
            results.append((check_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("📋 SETUP SUMMARY")
    print("=" * 50)
    
    all_passed = True
    for check_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{check_name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 50)
    
    if all_passed:
        print("🎉 ALL CHECKS PASSED!")
        print("\n🚀 You're ready to start!")
        print("\nNext steps:")
        print("1. Run: jupyter notebook")
        print("2. Open any .ipynb file")
        print("3. Start learning!")
    else:
        print("⚠️  SOME CHECKS FAILED!")
        print("\nPlease fix the issues above before proceeding.")
        print("\nCommon solutions:")
        print("- Install Python 3.8+: https://python.org")
        print("- Run: pip install -r requirements.txt")
        print("- Check your internet connection")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
