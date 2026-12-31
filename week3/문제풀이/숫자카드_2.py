
import sys
input = sys.stdin.readline

n = int(input().strip())
card_list = list(map(int, input().split()))

cnt = {}
for card in card_list :
    if card not in cnt : cnt[card] = 1
    else : cnt[card] += 1

m = int(input().strip())
check_list = list(map(int, input().split()))

for card in check_list :
    if card in cnt :
        print(cnt[card], end = " ")
    else : print(0, end = " ")