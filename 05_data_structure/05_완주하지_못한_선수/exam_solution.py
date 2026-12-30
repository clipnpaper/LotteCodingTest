# =====================================================================
#  [PGS 42576] 완주하지 못한 선수 - 정답 코드
#  https://school.programmers.co.kr/learn/courses/30/lessons/42576
# =====================================================================

from collections import Counter


def solution(participant, completion):
    # Counter 끼리의 뺄셈은 개수가 남은 항목만 남긴다
    remain = Counter(participant) - Counter(completion)
    return list(remain)[0]
