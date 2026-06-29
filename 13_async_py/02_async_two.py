import asyncio
import time


async def brew(name):
    print(f"Starting to brew tea for {name}")
    await asyncio.sleep(3)
    # time.sleep(3)
    print(f"Finished brewing tea for {name}")


async def main():
    await asyncio.gather(
        brew("Masala chai"),
        brew("Ginger chai"),
        brew("Lemon chai"),
    )


asyncio.run(main())
