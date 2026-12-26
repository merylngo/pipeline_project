from typing import Any
import multiprocessing as mp
import math
import hashlib


def get_text_complexity(post: dict[str, Any]):
    return len(post["body"]) * sum(math.sin(i) for i in range(1_000_000))


def get_hash(post: dict[str, Any]):
    text = post["title"] + post["body"]
    text_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()

    return text_hash


def analyze_post(post: dict[str, Any]):
    post["complexity_score"] = get_text_complexity(post)
    post["text_hash"] = get_hash(post)

    with locker:
        counter.value += 1

    return post


def monitor(queue: mp.Queue):
    while True:
        post_id = queue.get()

        if post_id is None:
            break

        print(f"[Monitor] Пост {post_id} обработан", flush=True)


def init_worker(shared_counter, shared_locker):
    global counter, locker

    counter, locker = shared_counter, shared_locker


def analyze_all_posts(posts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    posts = [post for post in posts if post is not None]
    queue = mp.Queue()
    counter = mp.Value("i", 0)
    lock = mp.Lock()

    monitor_process = mp.Process(target=monitor, args=(queue,))
    monitor_process.start()

    cpu_count = mp.cpu_count()

    results = []
    with mp.Pool(
        processes=cpu_count,
        initializer=init_worker,
        initargs=(counter, lock),
    ) as pool:
        for post in pool.imap_unordered(analyze_post, posts):
            results.append(post)
            queue.put(post["id"])

    queue.put(None)
    monitor_process.join()

    return results
