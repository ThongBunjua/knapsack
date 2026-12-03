#6710990
#Prathomporn Bunjua
#542

import sys
import time
sys.setrecursionlimit(10000)

calls = 0

N, M = map(int, input().split())
w = list(map(int, input().split()))
v = list(map(int, input().split()))


def maxVal(i, C):
    global calls
    calls += 1

    if i == N:
        return 0
    skip = maxVal(i + 1, C)
    if w[i] <= C:
        take = v[i] + maxVal(i + 1, C - w[i])
    else:
        take = -1
    return max(skip, take)


t1 = time.process_time()
ans = maxVal(0, M)
t2 = time.process_time()

print(ans)
print("recursive calls:", calls)
print(f"Execution time: {(t2 - t1) * 1000:.6f} ms")
