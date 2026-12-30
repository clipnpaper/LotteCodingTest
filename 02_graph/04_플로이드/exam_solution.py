# =====================================================================
#  [BOJ 11404] 플로이드 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/11404
# =====================================================================

def solution(n, buses):
    INF = float("inf")
    d = [[INF] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0  # 자기 자신

    for a, b, c in buses:
        # 같은 노선이 여러 개면 가장 싼 것만
        d[a - 1][b - 1] = min(d[a - 1][b - 1], c)

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]

    return [[0 if x == INF else x for x in row] for row in d]
