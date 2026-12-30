
import os

for i in range(1, 11) :
    if os.path.exists(f"./week{i}") == False :

        os.mkdir(f"./week{i}")
        os.makedirs(f"./week{i}/개념", exist_ok=True)
        os.makedirs(f"./week{i}/문제풀이", exist_ok=True)

        print(f"{i}번째 주 폴더 생성 완료")

    else : print(f"{i}번째 주 폴더는 이미 있습니다.")

#각 주차 0번째가 개념문항, 1번째가 문제문항
week_dict = {4 : [["제로", "오큰수", "카드2", "AC", "카드_정렬하기", "절댓값_힙"], ["스택", "큐", "덱", "최소_힙", "최대_힙"]],
             5 : [["소셜_네트워킹_어플리케이션", "최소_스패닝_트리", "트리의_부모_찾기", "트리와_쿼리"], ["집합의_표현", "여행_가자", "사이클_게임", "트리의_지름"]]}

for i in range(4, 6) :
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