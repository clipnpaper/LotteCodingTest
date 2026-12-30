# =====================================================================
#  [BOJ 11047] 동전 0 - 정답 코드
#  https://www.acmicpc.net/problem/11047
# =====================================================================

def solution(coins, k):
    count = 0
    for c in reversed(coins):
        count += k // c
        k %= c
    return count
