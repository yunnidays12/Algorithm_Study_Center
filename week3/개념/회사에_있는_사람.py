
n = int(input())
people = set()

for _ in range(n) :
    name, command = map(str, input().split())
    if command == "enter" : people.add(name)
    else : people.discard(name)

answer = list(people)
answer.sort(reverse=True)

for name in answer : print(name)