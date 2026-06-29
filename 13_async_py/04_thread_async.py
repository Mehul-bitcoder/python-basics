import asyncio
import time
from concurrent.futures import ThreadPoolExecutor


def check_stock(item):
    print(f"Checking stock for {item}")
    time.sleep(1)  # Simulate a blocking I/O operation
    return f"{item} is in stock!"


async def heartbeat(stop_event):
    while not stop_event.is_set():
        print("Event loop is free ❤️")
        await asyncio.sleep(0.5)


async def main():
    loop = asyncio.get_running_loop()
    stop_event = asyncio.Event()
    heartbeat_task = asyncio.create_task(heartbeat(stop_event))  # 👈

    with ThreadPoolExecutor() as pool:
        result = await loop.run_in_executor(pool, check_stock, "Laptop")
        print(result)
    print("Finished checking stock.")

    stop_event.set()
    await heartbeat_task


asyncio.run(main())
print("hello world")
