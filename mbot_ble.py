import asyncio
import struct
from bleak import BleakClient, BleakScanner

WRITE_UUID = "0000ffe3-0000-1000-8000-00805f9b34fb"

class MBotBLE:
    def __init__(self):
        self.client = None

    async def connect(self, name="Makeblock_LE"):
        print(f"Zoeken naar {name}...")
        device = await BleakScanner.find_device_by_name(name, timeout=10.0)
        if not device:
            raise Exception(f"'{name}' niet gevonden! Staat de mBot aan en is Chrome dicht?")
        self.client = BleakClient(device)
        await self.client.connect()
        print("Draadloos verbonden met de mBot!")

    async def drive(self, left, right):
        # Snelheid van -255 tot 255 (linkermotor moet geïnverteerd worden)
        left_actual = max(-255, min(255, -int(left)))
        right_actual = max(-255, min(255, int(right)))
        packet = bytearray([0xFF, 0x55, 0x07, 0x00, 0x02, 0x05]) + struct.pack('<hh', left_actual, right_actual)
        await self.client.write_gatt_char(WRITE_UUID, packet)

    async def stop(self):
        await self.drive(0, 0)

    async def set_color(self, red, green, blue, led=0):
        # led: 0 = allebei, 1 = links, 2 = rechts (waarden 0-255)
        packet = bytearray([0xFF, 0x55, 0x09, 0x00, 0x02, 0x08, 0x07, 0x02, led, int(red), int(green), int(blue)])
        await self.client.write_gatt_char(WRITE_UUID, packet)

    async def disconnect(self):
        if self.client and self.client.is_connected:
            await self.stop()
            await self.client.disconnect()
