import asyncio


async def slow_task():
    """Simulates a very long execution (10 seconds)"""
    print("Задача почалася, вона займе 10 секунд...")
    await asyncio.sleep(10)
    print("Задача успішно завершена!")


async def main():
    print("Запуск задачі з таймаутом 5 секунд...")

    try:
        await asyncio.wait_for(slow_task(), timeout=5.0)

    except asyncio.TimeoutError:
        print("Помилка: Перевищено час очікування (TimeoutError)!")
        print("Програма не стала чекати завершення slow_task.")


if __name__ == "__main__":
    asyncio.run(main())
