# pyqrgen - Python QR Code Generator

A command-line tool that generates QR codes from text and URLs, outputting them as text or graphics files.

This tool was created with Claude Code using Ollama as local LLM provider with qwen3-coder:30b as model. 
It was mostly a test of how efficient a small tool can be build with a small local coding model. And I needed an easy commandline QR code generator anyway. 

## Files

 - PROMPT.md          - the prompt files that was used to instruct the coding agent what to work on
 - README.md          - the documentation and project description 
 - TODO.md            - a list of individual tasks that was created and checked off by the coding agent during the development cycle
 - pyqrgen.py         - the tool itself
 - requirements.txt   - list of required python libraries that the coding agent decided to use

## Features

- Generate QR codes from text or URLs
- Support for multiple output formats: PNG, JPG, TXT
- Customizable dimensions for output images
- Transparent background support for PNG files
- Command-line interface with intuitive arguments

## Installation

1. Create a virtual environment:
   ```bash
   python3 -m venv venv
   ```

2. Activate the virtual environment:
   ```bash
   source venv/bin/activate
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
pyqrgen "Hello World"
pyqrgen -o image.png "Hello World"
pyqrgen -o image.jpg "https://example.com"
pyqrgen -x 200 -y 200 "Hello World"
pyqrgen --alpha "Hello World"
```

## Command Line Options

- `text` (required): Text or URL to encode in the QR code
- `-o, --output` (optional): Output file name (default: qr.png)
- `-x, --width` (optional): Width of the output image
- `-y, --height` (optional): Height of the output image
- `--alpha` (optional): Make background transparent (PNG only)

## Supported Output Formats

- `.png` - PNG image format
- `.jpg` - JPEG image format
- `.txt` - Text representation of the QR code

## Examples

```bash
# Generate a basic QR code
pyqrgen "Hello World"

# Generate a QR code in JPG format
pyqrgen -o website.jpg "https://www.example.com"

# Generate a QR code with custom dimensions
pyqrgen -x 300 -y 300 "Hello World"

# Generate a QR code with transparent background
pyqrgen --alpha "Hello World"
```

## Requirements

- Python 3.6+
- pyqrcode
- pillow
- pypng

## License

MIT
