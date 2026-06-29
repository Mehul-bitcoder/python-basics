from multiprocessing import Process, Value
import time


def increment_counter(counter):
    for _ in range(1_00_000):
        with counter.get_lock():  # Ensure atomic update
            counter.value += 1


if __name__ == "__main__":
    counter = Value("i", 0)  # Shared integer value initialized to 0
    processes = [Process(target=increment_counter, args=(counter,)) for _ in range(5)]
    [p.start() for p in processes]
    [p.join() for p in processes]
    print(f"Final counter value: {counter.value}")
