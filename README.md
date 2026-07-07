# Quick OCR Tool

This repository contains a set of OCR (Optical Character Recognition) tools that can extract text from images using both traditional OCR engines and modern AI models.

## Features

- **Traditional OCR**: Using EasyOCR for fast and accurate text extraction
- **AI-Powered OCR**: Using Ollama Cloud models for advanced text recognition
- **Continuous Mode**: A tool that runs continuously, processing images as you provide them
- **Multiple Language Support**: Support for over 80 languages
- **Command-Line Interface**: Easy-to-use CLI for quick OCR tasks

## Installation

### Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Ollama Cloud Setup (Optional)

To use the Ollama Cloud features, you need to:

1. Get an API key from [Ollama Cloud](https://ollama.com/settings/keys)
2. Set the environment variable:
   ```bash
   # On Windows (Command Prompt)
   set OLLAMA_API_KEY=your_api_key_here
   
   # On Windows (PowerShell)
   $env:OLLAMA_API_KEY="your_api_key_here"
   
   # On Linux/macOS
   export OLLAMA_API_KEY=your_api_key_here
   ```

## Usage

### Traditional OCR Tool

```bash
# Basic usage
python ocr_cli.py image.png

# Specify language
python ocr_cli.py --lang fr image.png

# Use Ollama (local installation)
python ocr_cli.py --ollama image.png
```

### Continuous OCR Tool

```bash
# Run the continuous OCR tool
python continuous_ocr.py

# Or on Windows
continuous_ocr.bat
```

The continuous tool will:
1. Prompt you for an image file path
2. Process the image using Ollama Cloud
3. Display the extracted text
4. Wait for the next file path
5. Continue until you type 'quit' or press Ctrl+C

## Supported Image Formats

- PNG (.png)
- JPEG (.jpg, .jpeg)
- BMP (.bmp)
- GIF (.gif)
- TIFF (.tiff)
- WEBP (.webp)

## File Size Limit

The maximum supported file size is 10 MB to ensure optimal performance and prevent memory issues.

## Tools Included

- `ocr_cli.py` - Main OCR command-line tool with multiple options
- `continuous_ocr.py` - Continuous mode OCR tool for processing multiple images
- `create_test_image.py` - Utility to create test images
- `test_ollama_cloud.py` - Test script for Ollama Cloud API connectivity
- `debug_ollama_cloud.py` - Debug script for analyzing API responses
- `test_streaming.py` - Test script for streaming response handling

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## Acknowledgments

- [EasyOCR](https://github.com/JaidedAI/EasyOCR) for traditional OCR functionality
- [Ollama](https://ollama.com) for AI-powered OCR models
- [Click](https://click.palletsprojects.com/) for command-line interface