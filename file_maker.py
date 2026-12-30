
import os

"""
for i in range(1, 11) :
    if os.path.exists(f"./week{i}") == False :

        os.mkdir(f"./week{i}")
        os.makedirs(f"./week{i}/개념", exist_ok=True)
        os.makedirs(f"./week{i}/문제풀이", exist_ok=True)

        print(f"{i}번째 주 폴더 생성 완료")

    else : print(f"{i}번째 주 폴더는 이미 있습니다.")
"""

#각 주차 0번째가 개념문항, 1번째가 문제문항
week_dict = {4 : [["제로", "오큰수", "카드2", "AC", "카드_정렬하기", "절댓값_힙"], ["스택", "큐", "덱", "최소_힙", "최대_힙"]],
             5 : [["소셜_네트워킹_어플리케이션", "최소_스패닝_트리", "트리의_부모_찾기", "트리와_쿼리"], ["집합의_표현", "여행_가자", "사이클_게임", "트리의_지름"]],
             6 : [["잃어버린_괄호", "강의실_배정", "GCD_합", "이항_계수_3"], ["동전_0", "ATM", "최대공약수와_최소공배수", "소수_찾기", "이항_계수_1", "회의실_배정", "Bouquet"]],
             7 : [["바이러스", "그림", "나이트의_이동", "토마토", "최소비용_구하기", "최소비용_구하기_2"], ["DFS와_BFS", "연결_요소의_개수", "미로_탐색", "최단경로"]],
             8 : [["2×n_타일링", "RGB거리", "가장_긴_증가하는_부분_수열", "가장_긴_증가하는_부분_수열_2"], ["1로_만들기", "1_2_3_더하기", "Frog_1", "Frog_2", "Vacation"]],
             9 : [["이동하기", "LCS", "벼락치기", "동전_2"], ["평범한_배낭", "Knapsack_1", "Knapsack_2", "동전_1"]],
             10 : [["1로_만들기_2", "LCS_2", "행렬_곱셈_순서", "팰린드롬"], ["가장_긴_증가하는_부분_수열_4", "파일_합치기", "Deque", "Slimes"]]}

for i in range(4, 11) :
    folder = f"./week{i}"

    for prob in week_dict[i][0] :
        file_path = f"{folder}/개념/{prob}.py"

        if not os.path.exists(file_path) :
            with open(file_path, "w", encoding="utf-8") as f :
                f.write(
                    "import sys \n"
                    "input = sys.stdin.readline \n")

    for prob in week_dict[i][1] :
        file_path = f"{folder}/문제풀이/{prob}.py"

        if not os.path.exists(file_path) :
            with open(file_path, "w", encoding="utf-8") as f :
                f.write(
                    "import sys \n"
                    "input = sys.stdin.readline \n")