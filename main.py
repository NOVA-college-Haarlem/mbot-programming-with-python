import asyncio
from mbot_ble import MBotBLE

async def main():
    bot = MBotBLE()
    await bot.connect()

    try:
        # --- VANAF HIER SCHRIJVEN STUDENTEN HUN CODE ---
        i = 0
        while i < 4:
            await move(bot)
            await turn(bot)
            i += 1

    finally:
        await bot.stop()                # Stoppen
        await bot.disconnect()

async def turn(bot):
    await bot.set_color(255, 0, 0)  # Set lights to RED
    await bot.drive(-120, 120)      # Turn around
    await asyncio.sleep(1)

async def move(bot):
    await bot.set_color(0, 255, 0)  # Set lights to GREEN
    await bot.drive(100, 100)       # Drive forward
    await asyncio.sleep(1.5)
  

asyncio.run(main())
