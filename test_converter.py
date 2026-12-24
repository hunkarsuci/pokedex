import tempfile
import unittest
from pathlib import Path
from PIL import Image
from JPGtoPNGconverter2 import convert


class ConverterTest(unittest.TestCase):
    def test_collisions_and_invalid_images(self):
        with tempfile.TemporaryDirectory() as root:
            src, dst = Path(root) / "src", Path(root) / "dst"
            src.mkdir()
            dst.mkdir()
            for name in ("a.JPG", "a.png", "b.jpg"):
                Image.new("RGB", (4, 4), "red").save(src / name)
            (src / "broken.jpg").write_bytes(b"invalid")
            Image.new("RGB", (4, 4), "blue").save(dst / "a.png")
            original = (dst / "a.png").read_bytes()
            self.assertEqual(convert(src, dst), 1)
            self.assertEqual(len(list(dst.glob("*.png"))), 4)
            self.assertEqual((dst / "a.png").read_bytes(), original)
            self.assertEqual(convert(src / "missing", dst), 2)
