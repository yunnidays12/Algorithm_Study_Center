
n = int(input())
a_list = list(map(int, input().split()))
cnt = [0] * 10001

for num in a_list : cnt[num] += 1
ans, count = 0, 0

for i in range(0, 10001) :
    if cnt[i] > 0 :
        if cnt[i] > count : count = cnt[i] ; ans = i

print(ans, count, sep=" ")