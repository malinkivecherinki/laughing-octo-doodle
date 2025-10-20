#!/usr/bin/env python3
"""
ImageProcessor - Image processing and manipulation library.
"""

from PIL import Image
from pathlib import Path
from typing import Tuple, Optional

class ImageProcessor:
    """Image processing utilities."""
    def __init__(self, image_path: str):
        self.image = Image.open(image_path)
        self.path = Path(image_path)
    
    def resize(self, size: Tuple[int, int]) -> 'ImageProcessor':
        """Resize image."""
        self.image = self.image.resize(size)
        return self
    
    def rotate(self, degrees: int) -> 'ImageProcessor':
        """Rotate image."""
        self.image = self.image.rotate(degrees)
        return self
    
    def save(self, output_path: Optional[str] = None) -> None:
        """Save processed image."""
        if output_path is None:
            output_path = str(self.path.parent / f"processed_{self.path.name}")
        self.image.save(output_path)
    
    def get_info(self) -> dict:
        """Get image information."""
        return {
            "size": self.image.size,
            "mode": self.image.mode,
            "format": self.image.format
        }

if __name__ == "__main__":
    print("ImageProcessor module loaded")
