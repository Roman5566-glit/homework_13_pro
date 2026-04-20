import asyncio
import random
import time


async def download_page(url: str):
    """Simulate page download."""
    load_time = random.uniform(1, 5)

    print(f"Початок завантаження: {url}...")

    await asyncio.sleep(load_time)

    print(f"Сторінка {url} завантажена за {load_time:.2f} сек.")


async def main(urls: list):
    """Run concurrent download tasks."""
    tasks = [download_page(url) for url in urls]

    await asyncio.gather(*tasks)


if __name__ == "__main__":
    urls_list = [
        "https://google.com",
        "https://github.com",
        "https://python.org",
        "https://hillel.it",
        "https://stackoverflow.com"
    ]

    start_time = time.perf_counter()

    asyncio.run(main(urls_list))

    end_time = time.perf_counter()
    print(f"\nЗагальний час виконання програми: {end_time - start_time:.2f} сек.")