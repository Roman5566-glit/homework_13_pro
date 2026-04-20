from aiohttp import web
import asyncio


async def handle_hello(request):
    """Handler for the main page /"""
    return web.Response(text="Hello, World!")


async def handle_slow(request):
    """Handler for route /slow with simulated delay"""
    print("Прийнято запит на /slow. Починаю довгу операцію...")
    await asyncio.sleep(5)
    print("Операція на /slow завершена.")
    return web.Response(text="Operation completed")


async def make_app():
    """Creating and configuring an application"""
    app = web.Application()

    app.add_routes([
        web.get('/', handle_hello),
        web.get('/slow', handle_slow)
    ])

    return app


if __name__ == "__main__":
    print("Запуск асинхронного сервера на http://localhost:8080")
    print("Спробуйте відкрити /slow в одній вкладці і відразу / в іншій.")

    app = asyncio.run(make_app())
    web.run_app(app, port=8080)
