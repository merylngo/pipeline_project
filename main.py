import asyncio
import fetcher
import analyzer
import time


async def run_pipeline():
    start_time = time.perf_counter()
    
    all_posts = await fetcher.fetch_all_posts()
    analyzed_posts = analyzer.analyze_all_posts(all_posts)

    elapsed_time = time.perf_counter() - start_time

    print("=== Отчёт о работе пайплайна ===")
    print("Запрошено постов: 100")
    print(f"Успешно загружено: {len(all_posts)}")
    print(f"Успешно обработано (CPU): {len(analyzed_posts)}")
    print("Успешно сохранено (I/O): ")
    print(f"Общее время: {elapsed_time:.2f} сек.")


if __name__ == "__main__":
    asyncio.run(run_pipeline())
