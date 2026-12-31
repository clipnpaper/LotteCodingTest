# =====================================================================
#  [PGS 42578] 의상 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42578
# =====================================================================

# [흐름도]
#   [해시] 종류별 개수 세기
#      ▼
#   [곱하기] (개수+1) 을 모두 곱한다  (+1 = 안 입기)
#      ▼
#   [답] 곱 - 1 (전부 안 입는 경우)

def solution(clothes):
    # 종류 → 개수
    count = {}
    # 이름은 필요 없다
    for _, kind in clothes:
        # 처음 보는 종류는 0에서 시작
        count[kind] = count.get(kind, 0) + 1

    # 곱셈의 시작값
    answer = 1
    # 종류별 선택지
    for c in count.values():
        # 그 종류의 c 벌 + 안 입기
        answer *= c + 1

    # 아무것도 안 입는 1가지 제외
    return answer - 1
