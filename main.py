import asyncio
import time
import fetcher
import analyzer
import saver


def run_pipeline():
    start_time = time.perf_counter()

    all_posts = asyncio.run(fetcher.fetch_all_posts())
    all_posts = [post for post in all_posts if post is not None]
    analyzed_posts = analyzer.analyze_all_posts(all_posts)
    cnt_saved_posts = saver.save_all_posts(analyzed_posts)

    elapsed_time = time.perf_counter() - start_time

    print("=== Отчёт о работе пайплайна ===")
    print("Запрошено постов: 100")
    print(f"Успешно загружено: {len(all_posts)}")
    print(f"Успешно обработано (CPU): {len(analyzed_posts)}")
    print(f"Успешно сохранено (I/O): {cnt_saved_posts}")
    print(f"Общее время: {elapsed_time:.2f} сек.")


if __name__ == "__main__":
    run_pipeline()
