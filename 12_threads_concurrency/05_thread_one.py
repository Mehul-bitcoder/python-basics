import threading
import time


def boil_milk():
    print(f"boiling milk...")
    time.sleep(2)
    print(f"milk boiled")


def toast_bun():
    print(f"toasting bun...")
    time.sleep(3)
    print(f"bun toasted")


# boil_milk()
# toast_bun()

start = time.time()

t1 = threading.Thread(target=boil_milk)
t2 = threading.Thread(target=toast_bun)


t1.start()
t2.start()

t1.join()
t2.join()

end = time.time()
print(f"Both milk boiling and bun toasting completed in {end - start:.2f} seconds")
