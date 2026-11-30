import asyncio

async def task1():
    print("task 1 started")
    await asyncio.sleep(3)
    print("task 1 completed")

async def task2():
    print("task 2 started")
    await asyncio.sleep(4)
    print("task 2 completed")

async def greeting():
    await asyncio.gather(task1(), task2())

asyncio.run(greeting())