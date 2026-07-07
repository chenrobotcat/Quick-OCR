#!/usr/bin/env python3
"""
Simple test script for the fixed continuous OCR tool
"""

import os
import base64
import json
import requests


def validate_api_key(api_key):
    """Validate the format of the API key."""
    if not api_key:
        return False
    # Basic validation - check if it's a non-empty string
    return isinstance(api_key, str) and len(api_key) > 10


def test_streaming_response():
    """Test the streaming response handling."""
    api_key = os.getenv('OLLAMA_API_KEY')

    if not api_key:
        print("Error: OLLAMA_API_KEY environment variable not set.")
        return

    # Validate API key format
    if not validate_api_key(api_key):
        print("Error: Invalid OLLAMA_API_KEY format.")
        return

    # Simple test message
    url = "https://ollama.com/api/chat"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "qwen3.5",
        "messages": [
            {
                "role": "user",
                "content": "Say hello world"
            }
        ]
    }

    print("Testing streaming response...")
    try:
        response = requests.post(url, headers=headers, json=data, stream=True, timeout=(10, 30))

        if response.status_code != 200:
            print(f"Error: {response.status_code} - {response.text}")
            return

        full_content = ""
        for line in response.iter_lines():
            if line:
                decoded_line = line.decode('utf-8')
                try:
                    json_data = json.loads(decoded_line)
                    content = json_data.get('message', {}).get('content', '')
                    full_content += content
                    print(f"Content chunk: {repr(content)}")

                    if json_data.get('done', False):
                        break
                except json.JSONDecodeError as e:
                    print(f"Warning: Could not parse line as JSON: {e}")
                    continue

        print(f"\nFull content: {repr(full_content)}")
        print(f"Full content (formatted): {full_content}")

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please check your network connection.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    test_streaming_response()