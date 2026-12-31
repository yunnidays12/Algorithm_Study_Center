import sys
input = sys.stdin.readline

n = int(input().strip())
cnt = {}

for _ in range(n) :
    input_name = input().strip()
    if input_name not in cnt : cnt[input_name] = 1
    else : cnt[input_name] += 1

max_val = 0

for name in cnt :
    if cnt[name] > max_val : max_val = cnt[name]

answer = list(sorted(filter(lambda x : cnt[x] >= max_val, cnt), key= lambda x : x))

for name in answer : print(name)