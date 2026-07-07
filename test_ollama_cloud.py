#!/usr/bin/env python3
"""
Test script to verify Ollama Cloud API access
"""

import os
import requests


def validate_api_key(api_key):
    """Validate the format of the API key."""
    if not api_key:
        return False
    # Basic validation - check if it's a non-empty string
    return isinstance(api_key, str) and len(api_key) > 10


def test_ollama_cloud_api():
    """Test Ollama Cloud API access with a simple request."""
    api_key = os.getenv('OLLAMA_API_KEY')

    if not api_key:
        print("Error: OLLAMA_API_KEY environment variable not set.")
        return False

    # Validate API key format
    if not validate_api_key(api_key):
        print("Error: Invalid OLLAMA_API_KEY format.")
        return False

    url = "https://ollama.com/api/tags"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            print("Successfully connected to Ollama Cloud API!")
            print("Available models:")
            data = response.json()
            for model in data.get('models', []):
                print(f"  - {model.get('name')}")
            return True
        else:
            print(f"Error connecting to Ollama Cloud API: {response.status_code} - {response.text}")
            return False
    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please check your network connection.")
        return False
    except Exception as e:
        print(f"Error testing Ollama Cloud API: {e}")
        return False

if __name__ == '__main__':
    test_ollama_cloud_api()