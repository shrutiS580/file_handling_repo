# 1. async
# - Used before a function to make it an asynchronous function.
# - Such a function is also called a coroutine function
import asyncio
async def my_function():
    print("hello")
# 2. await
# - Used inside an asynchronous function.
# - It waits for an asynchronous operation to finish.
# - While waiting, other tasks can run.   
# 3. asyncio.sleep()
# - Pauses the current coroutine for a specified number of seconds.
# - Unlike time.sleep(), it allows other asynchronous tasks to run during the wait.
    await asyncio.sleep(4)
    print("task completed")
asyncio.run(my_function())    