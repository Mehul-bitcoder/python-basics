import threading
import time


def daemon_task():
    while True:
        print("Daemon task is running...")
        time.sleep(2)


threading.Thread(target=daemon_task, daemon=True).start()
# daemon threads : daemon true means the thread will terminate when the main program exits
# non-daemon threads : non-daemon true means the thread will keep running even if the main program exits

print("Main program done")
