#!/usr/bin/env python3
"""
Continuous OCR Tool

This tool runs continuously in the terminal, waiting for user to input file paths
and performing OCR using Ollama Cloud model.
"""

import os
import sys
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


def perform_ollama_cloud_ocr(image_path, api_key=None, model="qwen3.5"):
    """Perform OCR using Ollama Cloud with specified model."""
    # Check if API key is provided or available in environment variables
    if not api_key:
        api_key = os.getenv('OLLAMA_API_KEY')

    if not api_key:
        print("Error: OLLAMA_API_KEY environment variable not set.")
        print("Please set it using: export OLLAMA_API_KEY=your_api_key_here")
        return False

    # Validate API key format
    if not validate_api_key(api_key):
        print("Error: Invalid OLLAMA_API_KEY format.")
        return False

    # Check if image file exists
    if not os.path.exists(image_path):
        print(f"Error: Image file '{image_path}' not found.")
        return False

    # Check if it's a valid image file
    if not is_valid_image_file(image_path):
        print(f"Error: '{image_path}' is not a valid image file.")
        print("Supported formats: PNG, JPG, JPEG, BMP, GIF, TIFF, WEBP")
        return False

    # Encode image to base64
    print(f"Encoding image {image_path}...")
    try:
        base64_image = encode_image_to_base64(image_path)
    except ValueError as e:
        print(f"Error: {e}")
        return False
    except Exception as e:
        print(f"Error encoding image: {e}")
        return False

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
    print(f"Performing OCR using Ollama Cloud {model} model...")
    try:
        response = requests.post(url, headers=headers, json=data, stream=True, timeout=(10, 30))

        if response.status_code != 200:
            print(f"Error performing OCR with Ollama Cloud: {response.status_code} - {response.text}")
            return False

        # Collect the response content
        full_content = ""

        # Process the stream line by line
        for line in response.iter_lines():
            if line:
                decoded_line = line.decode('utf-8')
                try:
                    # Parse each line as JSON
                    json_data = json.loads(decoded_line)
                    # Extract content from the message
                    content = json_data.get('message', {}).get('content', '')
                    full_content += content

                    # Check if this is the final message
                    if json_data.get('done', False):
                        break
                except json.JSONDecodeError as e:
                    print(f"Warning: Could not parse line as JSON: {e}")
                    continue

        # Display results
        print("\nExtracted Text (Ollama Cloud):")
        print("=" * 40)
        if full_content.strip():
            print(full_content)
        else:
            print("No text was extracted from the image.")
        print("=" * 40)

        return True

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please check your network connection.")
        return False
    except requests.exceptions.RequestException as e:
        print(f"Network error performing OCR with Ollama Cloud: {e}")
        return False
    except Exception as e:
        print(f"Error performing OCR with Ollama Cloud: {e}")
        return False


def main():
    """Main function to run the continuous OCR tool."""
    print("Continuous OCR Tool")
    print("=" * 50)
    print("This tool uses Ollama Cloud model for OCR.")
    print("To use this tool, you need to set the OLLAMA_API_KEY environment variable.")
    print("Supported image formats: PNG, JPG, JPEG, BMP, GIF, TIFF, WEBP")
    print("Maximum file size: 10 MB")
    print("Press Ctrl+C to exit.\n")

    # Check if API key is available
    api_key = os.getenv('OLLAMA_API_KEY')
    if not api_key:
        print("Warning: OLLAMA_API_KEY environment variable not set.")
        print("Please set it using: export OLLAMA_API_KEY=your_api_key_here\n")

    # Default model
    model = "qwen3.5"

    while True:
        try:
            # Get file path from user
            user_input = input("Enter the path to an image file (or 'quit' to exit): ").strip()

            # Check if user wants to quit
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Exiting...")
                break

            # Skip empty input
            if not user_input:
                continue

            # Convert to Path object for better handling
            image_path = Path(user_input).resolve()

            # Perform OCR
            success = perform_ollama_cloud_ocr(str(image_path), api_key, model)

            if success:
                print("\nOCR completed successfully!\n")
            else:
                print("\nOCR failed. Please check the error message above.\n")

        except KeyboardInterrupt:
            print("\n\nInterrupted by user. Exiting...")
            break
        except EOFError:
            print("\n\nEnd of input. Exiting...")
            break
        except Exception as e:
            print(f"\nUnexpected error: {e}\n")


if __name__ == '__main__':
    main()