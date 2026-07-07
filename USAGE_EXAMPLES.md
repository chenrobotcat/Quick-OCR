# OCR CLI Tool Usage Examples

This file demonstrates various ways to use the OCR CLI tool.

## Basic Usage

1. Perform OCR on an image:
   ```
   python ocr_cli.py sample_image.png
   ```

2. Perform OCR on an image with specific language:
   ```
   python ocr_cli.py --lang en sample_image.png
   ```

3. Perform OCR with detailed output:
   ```
   python ocr_cli.py --detail 1 sample_image.png
   ```

## Multiple Languages

1. English and French:
   ```
   python ocr_cli.py --lang en --lang fr multilingual_image.png
   ```

2. Chinese (Simplified):
   ```
   python ocr_cli.py --lang ch_sim chinese_document.png
   ```

## Using the Batch File

If you're on Windows, you can use the batch file for easier access:

```
ocr.bat sample_image.png
```

## Output Examples

### Simple Output (detail=0):
```
Extracted Text:
========================================
Hello World!
This is a sample document.
It contains multiple lines of text.
```

### Detailed Output (detail=1):
```
Extracted Text with Coordinates:
========================================
Text: Hello World!
Confidence: 0.98
Coordinates: [[100, 50], [300, 50], [300, 100], [100, 100]]
--------------------
Text: This is a sample document.
Confidence: 0.95
Coordinates: [[100, 120], [400, 120], [400, 170], [100, 170]]
--------------------
```

## Tips

1. For best results, use clear, high-resolution images
2. Ensure good contrast between text and background
3. For documents, scan or photograph them straight-on
4. If text is not detected, try different languages
5. Use GPU acceleration for faster processing when available