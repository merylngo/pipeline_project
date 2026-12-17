import asyncio
import aiohttp
from typing import Any


API_URL = "https://jsonplaceholder.typicode.com/posts/{post_id}"


async def fetch_post(
    session: aiohttp.ClientSession, post_id: int, semaphore: asyncio.Semaphore
):
    url = API_URL.format(post_id=post_id)

    async with semaphore:
        async with session.get(url) as response:
            response.raise_for_status()
            return await response.json()


async def fetch_all_posts() -> list[dict[str, Any]]:
    semaphore = asyncio.Semaphore(5)

    async with aiohttp.ClientSession() as session:
        tasks = []
        for id in range(1, 101):
            tasks.append(asyncio.create_task(fetch_post(session, id, semaphore)))

        results = await asyncio.gather(*tasks, return_exceptions=True)

    return None if Exception in results else results
