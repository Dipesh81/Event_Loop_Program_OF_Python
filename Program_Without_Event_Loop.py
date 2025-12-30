import time
from datetime import datetime

def now():
    return datetime.now().strftime("%H:%M:%S")

def task1():
    print(now(), "Task 1 started")
    time.sleep(2)   # BLOCKING
    print(now(), "Task 1 finished")

def task2():
    print(now(), "Task 2 started")
    time.sleep(1)   # BLOCKING
    print(now(), "Task 2 finished")

start = time.time()

task1()
task2()

end = time.time()
print("Total Time:", round(end - start, 2), "seconds")
