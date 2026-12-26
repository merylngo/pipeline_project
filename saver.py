import time
from typing import Any
from queue import Queue, Empty
from threading import Thread, Lock, Event


def print_progress_bar(
    counter: dict[str, int],
    total: int,
    counter_lock: Lock,
    event: Event,
) -> None:
    while not event.wait(2):
        with counter_lock:
            saved = counter["saved"]

        print(f">>> Прогресс сохранения: {saved} / {total}")


def save_post(post_data: dict[str, Any], lock: Lock) -> None:
    time.sleep(0.5)

    with lock:
        with open("results.log", "a", encoding="utf-8") as f:
            f.write(
                f"Post ID: {post_data['id']} | "
                f"Title: {post_data['title']} | "
                f"Complexity: {post_data['complexity_score']:.4f} | "
                f"Hash: {post_data['text_hash']}\n"
            )


def worker(
    queue: Queue[dict[str, Any]],
    lock: Lock,
    counter: dict[str, int],
    counter_lock: Lock,
) -> None:
    while True:
        try:
            post = queue.get_nowait()
        except Empty:
            return

        save_post(post, lock)

        with counter_lock:
            counter["saved"] += 1


def save_all_posts(posts: list[dict[str, Any]]) -> int:
    queue: Queue[dict[str, Any]] = Queue()
    lock = Lock()
    event = Event()
    counter: dict[str, int] = {"saved": 0}
    counter_lock = Lock()

    for post in posts:
        queue.put(post)

    threads_ls: list[Thread] = []

    for _ in range(5):
        threads_ls.append(
            Thread(target=worker, args=(queue, lock, counter, counter_lock))
        )

    monitor = Thread(
        target=print_progress_bar,
        args=(counter, len(posts), counter_lock, event),
    )
    monitor.start()

    for th in threads_ls:
        th.start()

    for th in threads_ls:
        th.join()

    event.set()
    monitor.join()

    return counter["saved"]
