import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Create a blank white image
width, height = 800, 600
image = Image.new('RGB', (width, height), 'white')
draw = ImageDraw.Draw(image)

# Add some text to the image
draw.text((50, 50), "Hello World!", fill='black')
draw.text((50, 100), "This is a test image for OCR.", fill='black')
draw.text((50, 150), "EasyOCR should be able to read this text.", fill='black')

# Save the image
image.save('test_image.png')
print("Test image created successfully!")