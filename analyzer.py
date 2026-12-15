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


def analyze_post(post):
    post["complexity_score"] = get_text_complexity(post)
    post["text_hash"] = get_hash(post)
    return post


def analyze_all_posts(posts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    posts = [post for post in posts if post is not None]

    cpu_count = mp.cpu_count()

    with mp.Pool(cpu_count) as pool:
        posts = pool.map(analyze_post, posts)

    return posts
