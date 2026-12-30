# =====================================================================
#  [BOJ 1541] 잃어버린 괄호 - 정답 코드
#  https://www.acmicpc.net/problem/1541
# =====================================================================

def solution(expr):
    # '-' 기준으로 나누고, 각 덩어리의 합을 구한다
    groups = [sum(map(int, g.split("+"))) for g in expr.split("-")]
    return groups[0] - sum(groups[1:])
