from multiprocessing import Process, Queue


def prepare_chai(queue, num):
    queue.put(f"Chai is ready for {num}!")


if __name__ == "__main__":
    queue = Queue()
    processes = [Process(target=prepare_chai, args=(queue, i)) for i in range(3)]
    [p.start() for p in processes]
    [p.join() for p in processes]
    # Get all 3 messages from queue
    for _ in range(3):
        print(queue.get())
