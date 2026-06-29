import asyncio
import threading
import time


def background_task():
    while True:
        print("health check is running...")
        time.sleep(1)


async def fetch_orders():
    await asyncio.sleep(3)  # Simulate a blocking I/O operation
    print("Fetched orders")


threading.Thread(target=background_task, daemon=True).start()

asyncio.run(fetch_orders())
