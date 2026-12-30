
import os

for i in range(1, 11) :
    if os.path.exists(f"./week{i}") == False :

        os.mkdir(f"./week{i}")
        os.makedirs(f"./week{i}/개념", exist_ok=True)
        os.makedirs(f"./week{i}/문제풀이", exist_ok=True)

        print(f"{i}번째 주 폴더 생성 완료")

    else : print(f"{i}번째 주 폴더는 이미 있습니다.")