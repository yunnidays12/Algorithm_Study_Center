
import sys
input = sys.stdin.readline

n, m = map(int, input().split())
num_to_poketmon = {}
poketmon_to_num = {}

for i in range(1, n+1) :
    input_poketmon = input().strip()
    num_to_poketmon[i] = input_poketmon
    poketmon_to_num[input_poketmon] = i

for _ in range(m) :
    input_qus = input().strip()
    if input_qus.isdigit() == True :
        print(num_to_poketmon[int(input_qus)])
    else : print(poketmon_to_num[input_qus])