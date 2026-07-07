import click
import easyocr
from PIL import Image
import sys
import os
import base64
import json
import subprocess


@click.command()
@click.option('--lang', '-l', multiple=True, default=['en'], help='Language(s) to use for OCR (can be specified multiple times)')
@click.option('--detail', '-d', default=0, type=int, help='Level of detail for output (0: simple text, 1: detailed with coordinates)')
@click.option('--gpu', '-g', default=True, type=bool, help='Use GPU if available')
@click.option('--ollama', '-o', is_flag=True, help='Use Ollama for OCR with multimodal model')
@click.option('--model', '-m', default='qwen3-vl', help='Ollama model to use for OCR (default: qwen3-vl)')
@click.argument('image_path', type=click.Path(exists=True))
def ocr_cli(image_path, lang, detail, gpu, ollama, model):
    """Perform OCR on an image and display the extracted text."""

    # Use Ollama for OCR if requested
    if ollama:
        perform_ollama_ocr(image_path, model)
        return

    # Check if image file exists
    if not os.path.exists(image_path):
        print(f"Error: Image file '{image_path}' not found.")
        sys.exit(1)

    # Initialize EasyOCR reader
    try:
        print("Initializing OCR reader...")
        reader = easyocr.Reader(lang, gpu=gpu)
    except Exception as e:
        print(f"Error initializing OCR reader: {e}")
        sys.exit(1)

    # Perform OCR
    try:
        print(f"Performing OCR on {image_path}...")
        result = reader.readtext(image_path, detail=detail)
    except Exception as e:
        print(f"Error performing OCR: {e}")
        sys.exit(1)

    # Display results
    if detail == 0:
        # Simple text output
        print("\nExtracted Text:")
        print("=" * 40)
        for text in result:
            print(text)
    else:
        # Detailed output with coordinates
        print("\nExtracted Text with Coordinates:")
        print("=" * 40)
        for detection in result:
            if len(detection) == 2:
                # Format: (coordinates, text)
                coords, text = detection
                print(f"Text: {text}")
                print(f"Coordinates: {coords}")
                print("-" * 20)
            elif len(detection) == 3:
                # Format: (coordinates, text, confidence)
                coords, text, confidence = detection
                print(f"Text: {text}")
                print(f"Confidence: {confidence:.2f}")
                print(f"Coordinates: {coords}")
                print("-" * 20)


def encode_image_to_base64(image_path):
    """Encode image to base64 string."""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')


def perform_ollama_ocr(image_path, model):
    """Perform OCR using Ollama with multimodal model."""
    try:
        # Check if Ollama is running
        result = subprocess.run(['ollama', 'list'], capture_output=True, text=True, timeout=10)
        if result.returncode != 0:
            print("Error: Ollama is not running. Please start Ollama service.")
            sys.exit(1)
    except subprocess.TimeoutExpired:
        print("Error: Ollama is not responding. Please make sure Ollama service is running.")
        sys.exit(1)
    except FileNotFoundError:
        print("Error: Ollama is not installed. Please install Ollama first.")
        sys.exit(1)

    # Check if the specified model is available
    result = subprocess.run(['ollama', 'list'], capture_output=True, text=True)
    if model not in result.stdout:
        print(f"Warning: Model '{model}' is not installed.")
        print(f"Installing model '{model}'...")
        install_result = subprocess.run(['ollama', 'pull', model], capture_output=True, text=True)
        if install_result.returncode != 0:
            print(f"Error: Failed to install model '{model}'.")
            print(install_result.stderr)
            sys.exit(1)
        print(f"Model '{model}' installed successfully.")

    # Encode image to base64
    print(f"Encoding image {image_path}...")
    try:
        base64_image = encode_image_to_base64(image_path)
    except Exception as e:
        print(f"Error encoding image: {e}")
        sys.exit(1)

    # Prepare the prompt for OCR
    prompt = "Extract all text from this image. Provide only the extracted text, nothing else."

    # Create a temporary JSON file for the request
    import tempfile
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        request_data = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                    "images": [base64_image]
                }
            ]
        }
        json.dump(request_data, f)
        temp_file = f.name

    # Send request to Ollama
    print(f"Performing OCR using Ollama model '{model}'...")
    try:
        # Use ollama run with the JSON file
        result = subprocess.run(
            ['ollama', 'run', '--format', 'json', model],
            input=json.dumps(request_data),
            capture_output=True,
            text=True,
            encoding='utf-8'
        )

        # Clean up temp file
        os.unlink(temp_file)

        if result.returncode != 0:
            print(f"Error performing OCR with Ollama: {result.stderr}")
            sys.exit(1)

        # Try to parse the response as JSON first
        try:
            response = json.loads(result.stdout)
            text_content = response.get('message', {}).get('content', result.stdout)
        except json.JSONDecodeError:
            # If not JSON, use the raw output
            text_content = result.stdout

        # Display results
        print("\nExtracted Text (Ollama):")
        print("=" * 40)
        print(text_content)

    except Exception as e:
        print(f"Error performing OCR with Ollama: {e}")
        sys.exit(1)


if __name__ == '__main__':
    ocr_cli()