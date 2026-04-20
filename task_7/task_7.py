import time
import requests
import asyncio
import aiohttp
import threading
import multiprocessing
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

URL = "https://www.google.com"
COUNT = 50


def fetch_sync(url: str):
    """Synchronous request via requests"""
    try:
        response = requests.get(url, timeout=5)
        return response.status_code
    except Exception:
        return None


async def fetch_async(session: aiohttp.ClientSession, url: str):
    """Asynchronous request via aiohttp."""
    try:
        async with session.get(url, timeout=5) as response:
            await response.release()
            return response.status
    except Exception:
        return None


def run_sync():
    print("Запуск: СИНХРОННИЙ підхід...")
    start = time.perf_counter()
    for _ in range(COUNT):
        fetch_sync(URL)
    return time.perf_counter() - start


def run_threads():
    print("Запуск: БАГАТОПОТОКОВІСТЬ (Threading)...")
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=20) as executor:
        list(executor.map(fetch_sync, [URL] * COUNT))
    return time.perf_counter() - start


def run_processes():
    print("Запуск: БАГАТОПРОЦЕСОРНІСТЬ (Multiprocessing)...")
    start = time.perf_counter()
    num_cores = multiprocessing.cpu_count()
    with ProcessPoolExecutor(max_workers=num_cores) as executor:
        list(executor.map(fetch_sync, [URL] * COUNT))
    return time.perf_counter() - start


async def run_asyncio():
    print("Запуск: АСИНХРОННІСТЬ (AsyncIO)...")
    start = time.perf_counter()
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_async(session, URL) for _ in range(COUNT)]
        await asyncio.gather(*tasks)
    return time.perf_counter() - start


if __name__ == "__main__":
    results = {}

    results["Синхронно"] = run_sync()

    results["Потоки (Threads)"] = run_threads()

    results["Процеси (Processes)"] = run_processes()

    results["AsyncIO (один потік)"] = asyncio.run(run_asyncio())

    print("\n" + "=" * 45)
    print(f"{'Метод виконання':<25} | {'Час (сек)':<10}")
    print("-" * 45)

    sorted_results = sorted(results.items(), key=lambda x: x[1])

    for mode, duration in sorted_results:
        print(f"{mode:<25} | {duration:.4f} сек")

    print("=" * 45)
    print(f"Переможець: {sorted_results[0][0]}")
