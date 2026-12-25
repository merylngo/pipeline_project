import threading
import queue
from itertools import count  # для генерации целых чисел
from time import sleep

my_queue = queue.Queue()
count = count()



def producer(t: int | float):
    while True:
        i = next(count)
        my_queue.put(i)
        print(f"{threading.current_thread().name}\tput\t->\tQueue size = {my_queue.qsize()}")
        sleep(t)


def consumer(t: int | float):
    while True:
        n = my_queue.get()
        print(f"{threading.current_thread().name}\t<-\tget\t{n}")
        sleep(t)



thread_0 = threading.Thread(target=producer, args=(1,), name="producer_0", daemon=True)
thread_1 = threading.Thread(target=producer, args=(1,), name="producer_1", daemon=True)
thread_2 = threading.Thread(target=consumer, args=(0.1, ), name="consumer_1", daemon=True)
thread_3 = threading.Thread(target=consumer, args=(0.1, ), name="consumer_2", daemon=True)
thread_4 = threading.Thread(target=consumer, args=(0.1, ), name="consumer_3", daemon=True)
thread_0.start()
thread_1.start()
thread_2.start()
thread_3.start()
thread_4.start()
sleep(30)    