import asyncio
from mbot_ble import MBotBLE

async def main():
    bot = MBotBLE()
    await bot.verbind()

    try:
        # --- VANAF HIER SCHRIJVEN STUDENTEN HUN CODE ---
        i = 0
        while i < 4:
            await move(bot)
            await turn(bot)
            i += 1

    finally:
        await bot.stop()                # Stoppen
        await bot.sluit_af()

async def turn(bot):
    await bot.kleur(255, 0, 0)      # Zet lampjes op ROOD
    await bot.rijd(-120, 120)       # Draai een rondje
    await asyncio.sleep(1)

async def move(bot):
    await bot.kleur(0, 255, 0)      # Zet lampjes op GROEN
    await bot.rijd(100, 100)        # Rijd draadloos vooruit!
    await asyncio.sleep(1.5)
  

asyncio.run(main())
