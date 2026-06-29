from multiprocessing import Process
import time


def brew_tea(name):
    print(f"Starting to brew tea for {name}")
    time.sleep(3)
    print(f"Finished brewing tea for {name}")


if __name__ == "__main__":
    chai_makers = [
        Process(target=brew_tea, args=(f"Chai Maker for #{i+1}",)) for i in range(3)
    ]

    # print("check", chai_makers)

    # Start all processes
    for maker in chai_makers:
        maker.start()

    # Wait for all processes to finish
    for maker in chai_makers:
        maker.join()

    print("All tea brewed.")
