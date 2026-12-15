import asyncio
import time


async def foo(ls=[]):
    print("foo started", ls)
    await asyncio.sleep(0)

    ls.append(33)

    if len(ls) == 3:
        raise Exception("hello")

    print("foo finished", ls)


async def main():
    tasks = [asyncio.create_task(foo()) for _ in range(5)]
    await asyncio.sleep(0)
    print("main finished")

    start_time = time.perf_counter()
    results = await asyncio.gather(*tasks)
    print(f"time elapsed for tasks: {time.perf_counter() - start_time:.2f}")
    print(results)


if __name__ == "__main__":
    asyncio.run(main())
