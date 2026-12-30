# =====================================================================
#  [BOJ 9251] LCS - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/9251
# =====================================================================

def solution(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]  # 0행, 0열은 빈 문자열

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1  # 같은 글자를 이어 붙임
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])  # 한쪽 글자를 버림

    return dp[n][m]
