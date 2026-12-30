# =====================================================================
#  [BOJ 11049] 행렬 곱셈 순서 - 정답 코드
#  난이도 : 백준 골드 3
#  https://www.acmicpc.net/problem/11049
# =====================================================================

def solution(matrices):
    n = len(matrices)
    dp = [[0] * n for _ in range(n)]  # 행렬 1개는 비용 0

    for length in range(1, n):  # 구간 길이 - 1
        for s in range(n - length):
            e = s + length
            # k 를 기준으로 왼쪽(s~k)과 오른쪽(k+1~e)을 나눠 곱한다
            dp[s][e] = min(
                dp[s][k] + dp[k + 1][e] + matrices[s][0] * matrices[k][1] * matrices[e][1]
                for k in range(s, e)
            )

    return dp[0][n - 1]
