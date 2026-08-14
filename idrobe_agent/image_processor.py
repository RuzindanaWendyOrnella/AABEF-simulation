from typing import Dict, Optional, Tuple
import os


def extract_image_metadata(image_path: str) -> Dict:
    """Extract dominant color and basic metadata from an image using Pillow.

    Returns a dict with 'dominant_color', 'size', 'format', and 'error' (if any).
    """
    try:
        from PIL import Image
        from collections import Counter
    except ImportError:
        return {
            "error": "Pillow not installed. Install with: pip install Pillow",
            "dominant_color": None,
        }

    if not os.path.exists(image_path):
        return {"error": f"File not found: {image_path}", "dominant_color": None}

    try:
        img = Image.open(image_path)
        # Get image basic info
        size = img.size
        fmt = img.format

        # Convert to RGB if needed
        if img.mode != 'RGB':
            img = img.convert('RGB')

        # Resize for speed if very large
        if size[0] > 300 or size[1] > 300:
            img.thumbnail((300, 300))

        # Extract dominant color (simple mode-based extraction)
        pixels = list(img.getdata())
        # bin colors into a small palette
        quantized = [tuple(c // 50 * 50 for c in p) for p in pixels]
        counter = Counter(quantized)
        dominant = counter.most_common(1)[0][0]

        # map to a color name
        color_name = _color_to_name(dominant)

        return {
            "dominant_color": color_name,
            "rgb": dominant,
            "size": size,
            "format": fmt,
            "error": None,
        }
    except Exception as e:
        return {"error": str(e), "dominant_color": None}


def _color_to_name(rgb: Tuple[int, int, int]) -> str:
    """Simple RGB to color name mapping."""
    r, g, b = rgb
    if r > 200 and g > 200 and b > 200:
        return "white"
    if r < 50 and g < 50 and b < 50:
        return "black"
    if r > g and r > b:
        if r > 150:
            return "red"
        return "dark_red"
    if g > r and g > b:
        if g > 150:
            return "green"
        return "dark_green"
    if b > r and b > g:
        if b > 150:
            return "blue"
        return "dark_blue"
    if r > 150 and g > 100 and b < 100:
        return "orange"
    if r > 200 and g > 150 and b < 100:
        return "yellow"
    if r > 100 and g < 100 and b > 100:
        return "purple"
    if r > 100 and g > 100 and b < 100:
        return "brown"
    # fallback
    return "beige"
