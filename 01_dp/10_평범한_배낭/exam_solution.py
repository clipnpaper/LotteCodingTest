# =====================================================================
#  [BOJ 12865] 평범한 배낭 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/12865
# =====================================================================

def solution(k, items):
    # dp[w] : 무게 한도 w 에서 얻을 수 있는 최대 가치
    dp = [0] * (k + 1)

    for weight, value in items:
        # 뒤에서부터 돌아야 dp[w - weight] 가 '이 물건을 넣기 전' 값이다
        for w in range(k, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)

    return dp[k]
