import asyncio
import time
from datetime import datetime

def now():
    return datetime.now().strftime("%H:%M:%S")

async def task1():
    print(now(), "Task 1 started")
    await asyncio.sleep(2)   # NON-BLOCKING
    print(now(), "Task 1 finished")

async def task2():
    print(now(), "Task 2 started")
    await asyncio.sleep(1)
    print(now(), "Task 2 finished")

async def main():
    await asyncio.gather(task1(), task2())

start = time.time()
asyncio.run(main())
end = time.time()

print("Total Time:", round(end - start, 2), "seconds")
