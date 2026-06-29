from multiprocessing import Process
import time


def cpu_heavy():
    print("Starting CPU heavy task...")
    total = 0
    for i in range(10**8):
        total += i
    print("CPU heavy task completed.")


if __name__ == "__main__":
    start = time.time()
    processes = [Process(target=cpu_heavy) for _ in range(2)]
    [p.start() for p in processes]
    [p.join() for p in processes]
    end = time.time()
    print(f"Time taken with processes: {end - start:.4f} seconds")
