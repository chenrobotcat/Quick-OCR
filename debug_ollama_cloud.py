#!/usr/bin/env python3
"""
Debug script to see the actual response format from Ollama Cloud API
"""

import os
import base64
import json
import requests
from pathlib import Path


def is_valid_image_file(file_path):
    """Check if the file is a valid image file."""
    valid_extensions = {'.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff', '.webp'}
    return Path(file_path).suffix.lower() in valid_extensions


def encode_image_to_base64(image_path, max_size_mb=10):
    """Encode image to base64 string with size checking."""
    # Check file size
    file_size_mb = Path(image_path).stat().st_size / (1024 * 1024)
    if file_size_mb > max_size_mb:
        raise ValueError(f"Image file is too large ({file_size_mb:.1f} MB). Maximum size is {max_size_mb} MB.")

    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')


def validate_api_key(api_key):
    """Validate the format of the API key."""
    if not api_key:
        return False
    # Basic validation - check if it's a non-empty string
    return isinstance(api_key, str) and len(api_key) > 10


def debug_ollama_cloud_api(image_path, api_key=None, model="qwen3.5"):
    """Debug Ollama Cloud API response format."""
    # Check if API key is provided or available in environment variables
    if not api_key:
        api_key = os.getenv('OLLAMA_API_KEY')

    if not api_key:
        print("Error: OLLAMA_API_KEY environment variable not set.")
        return

    # Validate API key format
    if not validate_api_key(api_key):
        print("Error: Invalid OLLAMA_API_KEY format.")
        return

    # Check if image file exists
    if not os.path.exists(image_path):
        print(f"Error: Image file '{image_path}' not found.")
        return

    # Check if it's a valid image file
    if not is_valid_image_file(image_path):
        print(f"Error: '{image_path}' is not a valid image file.")
        print("Supported formats: PNG, JPG, JPEG, BMP, GIF, TIFF, WEBP")
        return

    # Encode image to base64
    print(f"Encoding image {image_path}...")
    try:
        base64_image = encode_image_to_base64(image_path)
    except ValueError as e:
        print(f"Error: {e}")
        return
    except Exception as e:
        print(f"Error encoding image: {e}")
        return

    # Prepare the prompt for OCR
    prompt = "Extract all text from this image. Provide only the extracted text, nothing else."

    # Prepare the request to Ollama Cloud
    url = "https://ollama.com/api/chat"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    data = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt,
                "images": [base64_image]
            }
        ]
    }

    # Send request to Ollama Cloud
    print(f"Sending request to Ollama Cloud {model} model...")
    try:
        response = requests.post(url, headers=headers, json=data, stream=True, timeout=(10, 30))

        print(f"Status code: {response.status_code}")
        print(f"Headers: {dict(response.headers)}")
        print("\nRaw response content:")
        print("-" * 50)

        # Read and display the raw response
        content = response.text
        print(repr(content))
        print("-" * 50)
        print("Formatted content:")
        print(content)

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please check your network connection.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print("Usage: python debug_ollama_cloud.py <image_path>")
        sys.exit(1)

    image_path = sys.argv[1]
    debug_ollama_cloud_api(image_path)