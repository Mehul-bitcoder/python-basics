import threading
import time


def prepare_tea(_type, wait_time):
    print(f"Preparing {_type} tea...")
    time.sleep(wait_time)
    print(f"{_type} tea is ready!")


p1 = threading.Thread(target=prepare_tea, args=("Green", 2))
p2 = threading.Thread(target=prepare_tea, args=("Black", 3))


p1.start()
p2.start()
p1.join()
p2.join()

print("Both teas are prepared.")
