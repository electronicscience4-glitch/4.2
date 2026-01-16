# سکانی ئای‌تووسی بۆ ڕاسپبێری پای پیکۆ
from machine import Pin, SoftI2C
import time

# دانانی پینەکانی I2C
# پینی ئاسایی: SCL=GP5, SDA=GP4
scl_pin = 5
sda_pin = 4

print("سکانی I2C - Raspberry Pi Pico")
print("=============================")
print(f"پینەکان: SCL=GP{scl_pin}, SDA=GP{sda_pin}")
print("چاوەڕوانی بۆ پەیوەندیکردن...")

# دانانی I2C
i2c = SoftI2C(scl=Pin(scl_pin), sda=Pin(sda_pin))

# گەڕان بەدوای ئامێرەکاندا
devices = i2c.scan()

if len(devices) == 0:
    print("هیچ ئامێرێکی I2C نەدۆزرایەوە!")
    print("تێبینی: دڵنیابە لە:")
    print("  1. پێکەوەبەستنی وایەرەکان")
    print("  2. پێدانی وزە بە ئامێرەکە")
    print("  3. پولاڵەپێکان (Pull-up resistors)")
else:
    print(f"کۆی ئامێرە دۆزراوەکان: {len(devices)}")
    print("----------------------------")
    
    for address in devices:
        print(f"ناونیشانی I2C: 0x{address:02X} ({address})")