import os
import random

def work(n: int):
    result = 0
    for y in range(n):
        result += y ** 2


def recurse(x: int):
    if x == 0:
        return
    if x % 3 == 0:
        work(random.randint(10000, 50000))
    if x % 4 == 0:
        work(random.randint(60000, 90000))
    recurse(x-1)


print(f"PID: {os.getpid()}")
while True:
    recurse(20)
