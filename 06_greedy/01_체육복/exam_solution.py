# =====================================================================
#  [PGS 42862] 체육복 - 정답 코드
#  https://school.programmers.co.kr/learn/courses/30/lessons/42862
# =====================================================================

def solution(n, lost, reserve):
    # 도난 + 여벌 겹침을 먼저 제거
    real_lost = set(lost) - set(reserve)
    real_reserve = set(reserve) - set(lost)

    for r in sorted(real_reserve):
        if r - 1 in real_lost:  # 앞번호에게 우선
            real_lost.remove(r - 1)
        elif r + 1 in real_lost:
            real_lost.remove(r + 1)

    return n - len(real_lost)
