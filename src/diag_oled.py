import sys
import os
import time

print("--- BCNOFNe hardware diagnosis (luma.oled) ---")

try:
    from luma.core.interface.serial import i2c
    from luma.oled.device import ssd1306
    from luma.core.render import canvas
    print("OK: luma.oled libraries imported successfully.")
except ImportError as e:
    print(f"FAIL: luma.oled import error: {e}")
    sys.exit(1)

print("Checking I2C hardware...")
if os.path.exists("/dev/i2c-1"):
    print("OK: /dev/i2c-1 found.")
    if os.access("/dev/i2c-1", os.R_OK | os.W_OK):
        print("OK: /dev/i2c-1 is readable and writable.")
    else:
        print("FAIL: /dev/i2c-1 permission denied (Check privileged mode).")
else:
    print("FAIL: /dev/i2c-1 NOT FOUND.")

print("Attempting to initialize OLED...")
try:
    serial = i2c(port=1, address=0x3C)
    device = ssd1306(serial)
    device.clear()
    print("OK: OLED display initialized!")
    
    with canvas(device) as draw:
        draw.text((10, 20), "BCNOFNe v2.1.0", fill="white")
        draw.text((10, 40), "HW DIAG: PASS", fill="white")
    
    print("MESSAGE: Look at your OLED! You should see 'BCNOFNe v2.1.0'.")
    time.sleep(5)
except Exception as e:
    print(f"FAIL: OLED initialization failed: {e}")

print("--- End of Diagnostics ---")
