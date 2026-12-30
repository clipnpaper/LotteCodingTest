# =====================================================================
#  [BOJ 2579] 계단 오르기 - 정답 코드
#  https://www.acmicpc.net/problem/2579
# =====================================================================

def solution(stairs):
    n = len(stairs)
    if n <= 2:
        return sum(stairs)  # 계단이 2개 이하면 모두 밟는 것이 최대

    s = [0] + stairs  # 1번 계단부터 쓰기 위해 0 추가
    dp = [0] * (n + 1)
    dp[1] = s[1]
    dp[2] = s[1] + s[2]

    for i in range(3, n + 1):
        jump = dp[i - 2] + s[i]  # 두 칸 점프해서 도착
        walk = dp[i - 3] + s[i - 1] + s[i]
        dp[i] = max(jump, walk)

    return dp[n]
