import asyncio
import time


async def producer(queue: asyncio.Queue):
    """Adds 5 tasks to the queue with a 1 second delay"""
    for i in range(1, 6):
        await asyncio.sleep(1)
        item = f"Завдання №{i}"
        await queue.put(item)
        print(f"Producer: Додав '{item}' у чергу")

    print("Producer: Усі завдання додано.")


async def consumer(name: str, queue: asyncio.Queue):
    """Takes a task from the queue and processes it for 2 seconds"""
    while True:
        item = await queue.get()

        print(f"Consumer {name}: Почав обробку '{item}'")
        await asyncio.sleep(2)
        print(f"Consumer {name}: Завершив '{item}'")
        queue.task_done()


async def main():
    queue = asyncio.Queue()

    producer_task = asyncio.create_task(producer(queue))

    consumers = [
        asyncio.create_task(consumer("A", queue)),
        asyncio.create_task(consumer("B", queue))
    ]

    await producer_task

    await queue.join()

    for c in consumers:
        c.cancel()

    print("\n--- Усі завдання оброблені, програма завершена ---")


if __name__ == "__main__":
    start_time = time.perf_counter()
    asyncio.run(main())
    end_time = time.perf_counter()
    print(f"Загальний час виконання: {end_time - start_time:.2f} сек.")
