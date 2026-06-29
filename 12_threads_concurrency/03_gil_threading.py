import threading
import time


def brew_tea():
    print(f"{threading.current_thread().name} started brewing tea")
    count = 0
    for _ in range(100_000_000):
        count += 1
    print(f"{threading.current_thread().name} finished brewing tea")


t1 = threading.Thread(target=brew_tea, name="Chai-Maker-1")
t2 = threading.Thread(target=brew_tea, name="Chai-Maker-2")

start_time = time.time()
t1.start()
t2.start()

t1.join()
t2.join()
end_time = time.time()

print(
    f"Both tea makers have finished brewing tea in {end_time - start_time:.2f} seconds"
)
