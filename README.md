# Image Compressor

Professional image compression tool that reduces file size while preserving resolution and visual quality. Built with Python and Pillow (PIL).

## Features

- **Multi-format support**: PNG, JPEG/JPG, and WebP
- **Resolution preservation**: Maintains original dimensions and quality
- **Format-optimized compression**:
  - **PNG**: Lossless compression with level 9 optimization
  - **JPEG**: Quality 85 (visually near-lossless), 4:4:4 subsampling
  - **WebP**: Lossless mode with method 6 for best quality
- **Metadata stripping**: Removes EXIF (GPS, camera info) to reduce file size
- **Simple CLI**: Easy to run from command line or via shell script

## Requirements

- Python 3.8+
- [Pillow](https://python-pillow.org/) (PIL) ≥ 10.0.0

## Installation

### Option 1: Using Virtual Environment (Recommended)

```bash
# Clone the repository
git clone https://github.com/mawkunnmyat/Image-Compressor.git
cd Image-Compressor

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Option 2: System-wide Install

```bash
pip3 install Pillow
# or
python3 -m pip install Pillow
```

## Usage

### Quick Run

```bash
./run.sh
```

The script uses the project's virtual environment if available, otherwise falls back to system Python 3.

### Direct Execution

```bash
# With venv activated
python image_compressor.py

# Or with system Python
python3 image_compressor.py
```

### Programmatic Usage

Edit `image_compressor.py` and call:

```python
compress_image_pro("input.png", "output-compressed.png")
```

## Project Structure

```
Image-Compressor/
├── image_compressor.py   # Main compression logic
├── run.sh                # Entry point script
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

## Compression Details

| Format | Strategy |
|--------|----------|
| PNG | `optimize=True`, `compress_level=9` |
| JPEG | `quality=85`, `subsampling=0` (4:4:4), `optimize=True` |
| WebP | `lossless=True`, `quality=100`, `method=6` |

## Notes for macOS Users

If `python` or `pip` commands are not found, use `python3` and `pip3` instead. Alternatively, add to `~/.zshrc`:

```bash
alias python=python3
alias pip=pip3
```

## License

MIT
