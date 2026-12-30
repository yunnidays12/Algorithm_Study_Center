import sys
input = sys.stdin.readline

n, m = map(int, input().split())
cnt = {}
word_list = set()

for _ in range(n) :
    word = input().strip()
    if len(word) >= m :
        if word not in cnt : cnt[word] = 1
        else : cnt[word] += 1
        word_list.add(word)

answer = sorted(list(word_list), key = lambda x : (-cnt[x], -len(x), x))

for word in answer : print(word)