import asyncio
import struct
from bleak import BleakClient, BleakScanner

WRITE_UUID = "0000ffe3-0000-1000-8000-00805f9b34fb"

class MBotBLE:
    def __init__(self):
        self.client = None

    async def verbind(self, naam="Makeblock_LE"):
        print(f"Zoeken naar {naam}...")
        device = await BleakScanner.find_device_by_name(naam, timeout=10.0)
        if not device:
            raise Exception(f"'{naam}' niet gevonden! Staat de mBot aan en is Chrome dicht?")
        self.client = BleakClient(device)
        await self.client.connect()
        print("Draadloos verbonden met de mBot!")

    async def rijd(self, links, rechts):
        # Snelheid van -255 tot 255 (linkermotor moet geïnverteerd worden)
        links_echt = max(-255, min(255, -int(links)))
        rechts_echt = max(-255, min(255, int(rechts)))
        pakket = bytearray([0xFF, 0x55, 0x07, 0x00, 0x02, 0x05]) + struct.pack('<hh', links_echt, rechts_echt)
        await self.client.write_gatt_char(WRITE_UUID, pakket)

    async def stop(self):
        await self.rijd(0, 0)

    async def kleur(self, rood, groen, blauw, led=0):
        # led: 0 = allebei, 1 = links, 2 = rechts (waarden 0-255)
        pakket = bytearray([0xFF, 0x55, 0x09, 0x00, 0x02, 0x08, 0x07, 0x02, led, int(rood), int(groen), int(blauw)])
        await self.client.write_gatt_char(WRITE_UUID, pakket)

    async def sluit_af(self):
        if self.client and self.client.is_connected:
            await self.stop()
            await self.client.disconnect()
