# Image to PDF Converter
===========================

A simple Python script to convert images to PDF files.

## Features
-----------

* Supports conversion of multiple image formats (.jpg, .png, .bmp, etc.)
* Allows user to specify output filename and directory
* Can handle high-resolution images without loss of quality

## Installation
-------------

```bash
pip install -r requirements.txt
```

## Usage Examples
----------------

### Command Line Interface (CLI)

```bash
python image_to_pdf.py --input image.jpg --output output.pdf
```

### Script Integration

```python
import os
from PIL import Image

# Define input and output paths
input_path = "image.jpg"
output_path = "output.pdf"

# Convert image to PDF
Image.convert(input_path, output_path)
```

## Requirements
-------------

* Python 3.6+
* Pillow (`pip install pillow`)

Note: This project uses the Pillow library for image processing.