import unittest
from io import BytesIO

import numpy as np
from PIL import Image, ImageDraw

from detector import analyze_image


def encode(image):
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


class DetectorTests(unittest.TestCase):
    def test_blank_image_does_not_invent_lane_or_damage(self):
        original, output, count, found = analyze_image(encode(Image.new("RGB", (640, 480), (110, 110, 110))))
        self.assertEqual(original.shape, output.shape)
        self.assertEqual(count, 0)
        self.assertFalse(found)

    def test_clear_markings_find_lane(self):
        image = Image.new("RGB", (640, 480), (80, 80, 80))
        draw = ImageDraw.Draw(image)
        draw.line((115, 479, 265, 260), fill="white", width=9)
        draw.line((525, 479, 375, 260), fill="white", width=9)
        _, _, _, found = analyze_image(encode(image))
        self.assertTrue(found)

    def test_small_image_rejected(self):
        with self.assertRaises(ValueError):
            analyze_image(encode(Image.new("RGB", (10, 10))))

    def test_invalid_image_rejected(self):
        with self.assertRaises(OSError):
            analyze_image(b"not an image")


if __name__ == "__main__":
    unittest.main()
