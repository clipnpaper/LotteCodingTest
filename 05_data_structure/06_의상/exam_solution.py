# =====================================================================
#  [PGS 42578] 의상 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42578
# =====================================================================

def solution(clothes):
    count = {}  # 종류 -> 옷 개수 (해시)
    for _, kind in clothes:
        count[kind] = count.get(kind, 0) + 1

    answer = 1
    for c in count.values():
        answer *= c + 1

    return answer - 1
