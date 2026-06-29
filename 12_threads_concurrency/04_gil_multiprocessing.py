from multiprocessing import Process, current_process
import time


def crunch_numbers():
    print(f"{current_process().name} started crunching numbers")
    count = 0
    for _ in range(100_000_000):
        count += 1
    print(f"{current_process().name} finished crunching numbers")


if __name__ == "__main__":
    start_time = time.time()

    p1 = Process(target=crunch_numbers, name="Number-Cruncher-1")
    p2 = Process(target=crunch_numbers, name="Number-Cruncher-2")

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    end_time = time.time()
    print(f"Both number crunchers have finished in {end_time - start_time:.2f} seconds")
