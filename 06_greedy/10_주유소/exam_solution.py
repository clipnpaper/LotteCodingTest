# =====================================================================
#  [BOJ 13305] 주유소 - 정답 코드
#  https://www.acmicpc.net/problem/13305
# =====================================================================

def solution(roads, prices):
    total = 0
    cheapest = float("inf")  # 지금까지 본 최저가

    for dist, price in zip(roads, prices):  # zip 이 마지막 도시 가격을 자동 제외
        cheapest = min(cheapest, price)
        total += cheapest * dist

    return total
