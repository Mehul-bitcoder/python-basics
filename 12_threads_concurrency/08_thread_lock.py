import threading
import time

counter = 0
lock = threading.Lock()


def increment_counter(lock):
    global counter
    for _ in range(1_00_000):
        with lock:  # Commented out to demonstrate race condition
            temp = counter
            for _ in range(10):
                pass
            counter = temp + 1


start = time.time()
threads = [threading.Thread(target=increment_counter, args=(lock,)) for _ in range(10)]

[t.start() for t in threads]
[t.join() for t in threads]
end = time.time()
print(f"Final counter value: {counter}")
print(f"Time taken: {end - start:.4f} seconds")
