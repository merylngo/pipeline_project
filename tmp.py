from multiprocessing import Queue, Process
from queue import Empty
from time import sleep


def worker(a: int, q: Queue):
    cnt = 0
    while cnt < 3:
        sleep(0.2)  ## имитируем сложное вычисление
        cnt += 1
        q.put(cnt)

    print("w1 ended")


def worker2(a: int, q: Queue):
    cnt = 0
    while cnt < 3:
        sleep(0.2)  ## имитируем сложное вычисление
        cnt += 1
    print("!!!", q.get(timeout=1))
    q.put(12345)


if __name__ == "__main__":
    q = Queue()

    p = Process(target=worker, args=(2, q))
    p.start()

    p1 = Process(target=worker2, args=(2, q))
    p1.start()

    try:
        for _ in range(10):
            print(q.get(timeout=1))
    except Empty as err:
        print("Empty q", err)

    p.join()
    p1.join()
