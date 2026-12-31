import sys
input = sys.stdin.readline

n, m = map(int, input().split())

A = set()
B = set()

for _ in range(n) :
    input_name = input().strip()
    A.add(input_name)

for _ in range(m) :
    input_name = input().strip()
    B.add(input_name)

answer = sorted(list(A&B), key = lambda x : x)
print(len(answer))
for name in answer : print(name)