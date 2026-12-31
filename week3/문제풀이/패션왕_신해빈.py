import sys
input = sys.stdin.readline

t = int(input().strip())
answer = []

for _ in range(t) :
    kind_of = {}
    n = int(input().strip())

    for _ in range(n) :
        name, kind = map(str, input().split())
        if kind not in kind_of :kind_of[kind] = [name]
        else : kind_of[kind].append(name)

    ans = 1

    for kind in kind_of :
        ans *= len(kind_of[kind]) + 1

    print(ans-1)