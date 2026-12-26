
A, B, X = map(int, input().split())
left, right = 0, X
ans = 0

while (left <= right) :
    mid = (left + right) // 2

    if A*mid + B*len(str(mid)) <= X :
        if mid > ans : ans = mid
        left = mid + 1

    else : right = mid - 1

if ans <= 10**9 :
    print(ans)

else : print(10**9)