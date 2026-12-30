
n = int(input())
a_list = list(map(int, input().split()))

unique = sorted(set(a_list))
coordinate = {val : index for index, val in enumerate(unique)}

answer = [coordinate[i] for i in a_list]
for num in answer : print(num, end = " ")