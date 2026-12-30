# =====================================================================
#  [PGS 42898] 등굣길 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/42898
# =====================================================================

def solution(m, n, puddles):
    MOD = 1_000_000_007
    water = {(x, y) for x, y in puddles}  # 빠른 조회를 위해 집합으로 변환

    # dp[y][x] : (x, y) 칸까지 오는 경로 수. 0행, 0열은 패딩
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    dp[1][1] = 1

    for y in range(1, n + 1):
        for x in range(1, m + 1):
            if (x, y) == (1, 1):
                continue
            if (x, y) in water:
                continue  # 0 으로 남겨 둔다
            dp[y][x] = (dp[y - 1][x] + dp[y][x - 1]) % MOD

    return dp[n][m]
