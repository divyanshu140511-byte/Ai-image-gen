from PIL import Image, ImageDraw, ImageFont
import os

def add_watermark(image):
    """
    Add a simple text watermark to the image.

    Args:
        image (PIL.Image): The image to watermark.

    Returns:
        PIL.Image: The watermarked image.
    """
    draw = ImageDraw.Draw(image)
    width, height = image.size

    # Use default font if available, else fallback
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except IOError:
        font = ImageFont.load_default()

    text = "AI Generated"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # Position at bottom right
    x = width - text_width - 10
    y = height - text_height - 10

    # Add semi-transparent background
    draw.rectangle([x-5, y-5, x + text_width + 5, y + text_height + 5], fill=(255, 255, 255, 128))

    # Add text
    draw.text((x, y), text, fill=(0, 0, 0, 128), font=font)

    return image
