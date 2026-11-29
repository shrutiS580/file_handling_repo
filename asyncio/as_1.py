import asyncio
async def task1():
    print("task 1 strated")
    await asyncio.sleep(2)
    print("task 1 completed") 
async def task2():
    print("task 2 started")
    await asyncio.sleep(5)
    print("task 2 completed")
async def task3():
    print("task 3 started")
    await asyncio.sleep(7)
    print("task 3 completed")     
async def main():
    await asyncio.gather(task1(), task2(),task3())

asyncio.run(main())      