#gpt의 코드 속도
import sys
input = sys.stdin.readline

cnt1, cnt2 = map(int, input().split())

# 두 개의 딕셔너리를 하나의 딕셔너리로 관리
name_to_num = {}
num_to_name = {}

# 첫 번째 입력 처리
for i in range(1, cnt1 + 1):
    text = input().strip()  # 개행 문자 제거
    name_to_num[text] = i
    num_to_name[i] = text

# 두 번째 입력 처리 및 결과 저장
res = []
for _ in range(cnt2):
    query = input().strip()
    if query.isdigit():  # 숫자인 경우 인덱스를 통해 이름 찾기
        res.append(num_to_name[int(query)])
    else:  # 문자인 경우 이름을 통해 인덱스 찾기
        res.append(name_to_num[query])

# 결과 출력
sys.stdout.write("\n".join(map(str, res)) + "\n")