
import sys

input = sys.stdin.readline

def check(mid, home_list) :
    # mid라는 최소 거리를 만족하면서 설치할 수 있는 공유기의 개수 반환
    cnt = 1
    last = 0

    for i in range(1, len(home_list)) :
        if home_list[i] >= home_list[last] + mid :
            cnt += 1
            last = i

    return cnt
    
n, c = map(int, input().split())
home_list = []
for _ in range(n) :
    home = int(input().strip())
    home_list.append(home)

home_list.sort()
left, right = 0, max(home_list)

while (left <= right) :
    
    mid = (left + right) // 2

    if check(mid, home_list) >= c :
        left = mid + 1
    else : right = mid - 1

print(right)