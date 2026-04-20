import asyncio
import aiohttp
import os
import time


async def download_image(url: str, filename: str, session: aiohttp.ClientSession):
    """Downloads an image from a URL and saves it locally"""
    try:
        async with session.get(url, timeout=15) as response:
            if response.status == 200:
                content = await response.read()
                with open(filename, 'wb') as f:
                    f.write(content)

                print(f"Зображення збережено: {filename}")
            else:
                print(f"Помилка завантаження {url}: Статус {response.status}")
    except Exception as e:
        print(f"Помилка при обробці {url}: {e}")


async def main():
    images_data = [
        ("https://www.python.org/static/img/python-logo.png", "python_logo.png"),
        ("https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png", "google_logo.png"),
        ("https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png", "github_logo.png")
    ]

    if not os.path.exists("downloads"):
        os.makedirs("downloads")

    start_time = time.perf_counter()

    async with aiohttp.ClientSession() as session:
        tasks = []
        for url, name in images_data:
            path = os.path.join("downloads", name)
            tasks.append(download_image(url, path, session))

        print(f"Починаємо завантаження {len(tasks)} зображень паралельно...")
        await asyncio.gather(*tasks)

    end_time = time.perf_counter()
    print(f"\nУсі операції завершені за {end_time - start_time:.2f} сек.")


if __name__ == "__main__":
    asyncio.run(main())
