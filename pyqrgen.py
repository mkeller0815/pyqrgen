#!/usr/bin/env python3
"""
pyqrgen - Python QR Code Generator

A command-line tool that generates QR codes from text and URLs,
outputting them as text or graphics files.
"""

import argparse
import pyqrcode
import sys
import os
from PIL import Image

def generate_qr_code(text, output_file, width=None, height=None, alpha=False):
    """
    Generate a QR code from text and save it to a file.

    Args:
        text (str): The text or URL to encode in the QR code
        output_file (str): The output filename
        width (int): Width of the output image
        height (int): Height of the output image
        alpha (bool): Whether to make the background transparent (PNG only)
    """
    # Generate the QR code
    qr = pyqrcode.create(text)

    # Determine output format from filename
    _, ext = os.path.splitext(output_file)
    ext = ext.lower()

    if ext == '.txt':
        # Save as text representation
        with open(output_file, 'w') as f:
            f.write(qr.terminal())
    elif ext in ['.png', '.jpg']:
        # Save as image
        qr.png(output_file, scale=10)

        # If dimensions specified, resize the image
        if width or height:
            if os.path.exists(output_file):
                with Image.open(output_file) as img:
                    # Calculate new dimensions preserving aspect ratio if only one dimension specified
                    if width and height:
                        new_size = (width, height)
                    elif width:
                        new_size = (width, int(img.height * width / img.width))
                    elif height:
                        new_size = (int(img.width * height / img.height), height)

                    resized_img = img.resize(new_size, Image.LANCZOS)
                    resized_img.save(output_file)

        # Handle transparency for PNG files if requested
        if ext == '.png' and alpha:
            if os.path.exists(output_file):
                # Open the image and make background transparent
                with Image.open(output_file) as img:
                    # Convert to RGBA if not already
                    if img.mode != 'RGBA':
                        img = img.convert('RGBA')

                    # Create a new image with transparent background
                    try:
                        # Use get_flattened_data for newer Pillow versions
                        datas = img.get_flattened_data()
                    except AttributeError:
                        # Fallback for older Pillow versions
                        datas = img.getdata()

                    new_data = []
                    for item in datas:
                        # If pixel is white (background), make it transparent
                        if item[:3] == (255, 255, 255):  # White background
                            new_data.append((255, 255, 255, 0))  # Transparent
                        else:
                            new_data.append(item)

                    img.putdata(new_data)
                    img.save(output_file)
    else:
        raise ValueError(f"Unsupported output format: {ext}")

def main():
    """Main function to parse arguments and generate QR code."""
    parser = argparse.ArgumentParser(description='Generate QR codes from text or URLs')
    parser.add_argument('text', help='Text or URL to encode in the QR code')
    parser.add_argument('-o', '--output', help='Output file (default: qr.png)', default='qr.png')
    parser.add_argument('-x', '--width', type=int, help='Width of the output image')
    parser.add_argument('-y', '--height', type=int, help='Height of the output image')
    parser.add_argument('--alpha', action='store_true', help='Make background transparent (PNG only)')

    args = parser.parse_args()

    # Validate arguments
    if args.width and args.width <= 0:
        print("Error: Width must be positive", file=sys.stderr)
        sys.exit(1)

    if args.height and args.height <= 0:
        print("Error: Height must be positive", file=sys.stderr)
        sys.exit(1)

    try:
        generate_qr_code(args.text, args.output, args.width, args.height, args.alpha)
        print(f"QR code generated successfully: {args.output}")
    except Exception as e:
        print(f"Error generating QR code: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()