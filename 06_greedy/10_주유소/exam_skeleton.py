# =====================================================================
#  [BOJ 13305] 주유소 - 빈칸 채우기 (2칸)
#  https://www.acmicpc.net/problem/13305
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 6 10 -s
# =====================================================================

def solution(roads, prices):
    total = 0
    cheapest = float("inf")

    for dist, price in zip(roads, prices):
        # TODO ① : 더 싼 곳을 만나면 갱신
        cheapest = __1__
        # TODO ② : 이 구간 비용
        total += __2__

    return total
