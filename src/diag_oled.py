import sys
import os

print("--- OLED Diagnostics ---")
try:
    import board
    print("OK: board imported")
except ImportError as e:
    print(f"FAIL: board import error: {e}")

try:
    import busio
    print("OK: busio imported")
except ImportError as e:
    print(f"FAIL: busio import error: {e}")

try:
    from PIL import Image
    print("OK: PIL (Pillow) imported")
except ImportError as e:
    print(f"FAIL: PIL import error: {e}")

try:
    import adafruit_ssd1306
    print("OK: adafruit_ssd1306 imported")
except ImportError as e:
    print(f"FAIL: adafruit_ssd1306 import error: {e}")

try:
    import luma.oled
    print("OK: luma.oled imported")
except ImportError as e:
    print(f"FAIL: luma.oled import error: {e}")

print("Checking I2C devices...")
if os.path.exists("/dev/i2c-1"):
    print("OK: /dev/i2c-1 exists")
    # パーミッション確認
    if os.access("/dev/i2c-1", os.R_OK | os.W_OK):
        print("OK: /dev/i2c-1 is readable and writable")
    else:
        print("FAIL: /dev/i2c-1 permission denied")
else:
    print("FAIL: /dev/i2c-1 does not exist")

print("--- End of Diagnostics ---")
