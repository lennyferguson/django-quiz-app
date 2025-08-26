#!/usr/bin/env python3
"""
Test script to verify Ollama API connectivity and functionality.
"""

import requests
import json
import sys

def test_ollama_connection():
    """Test if Ollama API is accessible and working."""
    try:
        # Test basic connectivity
        print("🔍 Testing Ollama API connectivity...")
        
        # Test if Ollama is running
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✅ Ollama API is accessible!")
            
            # Get available models
            models = response.json().get('models', [])
            if models:
                print(f"📋 Available models: {[model['name'] for model in models]}")
            else:
                print("⚠️  No models found. You may need to pull a model first.")
                print("   Try: ollama pull llama2")
        else:
            print(f"❌ Ollama API returned status code: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Ollama API. Is Ollama running?")
        print("   Start Ollama with: ollama serve")
        return False
    except requests.exceptions.Timeout:
        print("❌ Connection to Ollama API timed out.")
        return False
    except Exception as e:
        print(f"❌ Error connecting to Ollama: {e}")
        return False
    
    return True

def test_ollama_generation():
    """Test if Ollama can generate content."""
    try:
        print("\n🧪 Testing Ollama content generation...")
        
        # Simple test prompt
        payload = {
            "model": "llama2",
            "prompt": "Say 'Hello, Ollama is working!'",
            "stream": False
        }
        
        response = requests.post(
            "http://localhost:11434/api/generate",
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            content = result.get('response', '')
            print(f"✅ Ollama generated: {content.strip()}")
            return True
        else:
            print(f"❌ Generation failed with status code: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing generation: {e}")
        return False

def main():
    """Main test function."""
    print("🚀 Testing Ollama Local API Setup")
    print("=" * 40)
    
    # Test connection
    if not test_ollama_connection():
        print("\n❌ Ollama connection test failed!")
        print("   Please ensure Ollama is installed and running.")
        sys.exit(1)
    
    # Test generation
    if not test_ollama_generation():
        print("\n❌ Ollama generation test failed!")
        print("   Please ensure you have a model pulled (e.g., ollama pull llama2)")
        sys.exit(1)
    
    print("\n🎉 All tests passed! Ollama is ready to use with the Django app.")
    print("   You can now run: docker-compose up --build")

if __name__ == "__main__":
    main()
