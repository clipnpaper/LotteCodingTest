# =====================================================================
#  [BOJ 11399] ATM - 정답 코드
#  https://www.acmicpc.net/problem/11399
# =====================================================================

def solution(times):
    total = 0
    elapsed = 0  # 현재 사람이 끝나는 시각

    for t in sorted(times):
        elapsed += t
        total += elapsed

    return total
