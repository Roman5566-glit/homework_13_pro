import asyncio
import aiohttp
import time
from typing import List


async def fetch_content(url: str, session: aiohttp.ClientSession) -> str:
    """Performs an HTTP request and returns the page content or an error message"""
    try:
        async with session.get(url, timeout=10) as response:
            response.raise_for_status()
            content = await response.text()
            print(f"Успішно завантажено: {url} ({len(content)} символів)")
            return content
    except aiohttp.ClientError as e:
        return f"Помилка підключення до {url}: {e}"
    except asyncio.TimeoutError:
        return f"Помилка: Час очікування для {url} вичерпано."
    except Exception as e:
        return f"Непередбачена помилка для {url}: {e}"


async def fetch_all(urls: List[str]):
    """Loads the content of all pages in parallel"""
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_content(url, session) for url in urls]

        results = await asyncio.gather(*tasks)
        return results


async def main():
    urls_list = [
        "https://www.google.com",
        "https://www.python.org",
        "https://www.github.com",
        "https://nonexistent-site-test.com"
    ]

    start_time = time.perf_counter()

    print("Початок завантаження сторінок...")
    contents = await fetch_all(urls_list)

    end_time = time.perf_counter()

    print("\n--- Результати ---")
    for url, content in zip(urls_list, contents):
        summary = content[:50].replace('\n', ' ')
        print(f"URL: {url} | Результат: {summary}...")

    print(f"\nЗагальний час виконання: {end_time - start_time:.2f} сек.")


if __name__ == "__main__":
    asyncio.run(main())
