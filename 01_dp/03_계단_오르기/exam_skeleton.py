# =====================================================================
#  [BOJ 2579] 계단 오르기 - 빈칸 채우기 (3칸)
#  https://www.acmicpc.net/problem/2579
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 1 3 -s
# =====================================================================

def solution(stairs):
    n = len(stairs)
    if n <= 2:
        return sum(stairs)

    s = [0] + stairs
    dp = [0] * (n + 1)
    dp[1] = s[1]
    # TODO ① : 두 번째 계단까지의 최대
    dp[2] = __1__

    for i in range(3, n + 1):
        jump = dp[i - 2] + s[i]
        # TODO ② : i-1 을 밟았다면 그 전은 어디서?
        walk = __2__
        # TODO ③ : 둘 중 유리한 쪽
        dp[i] = __3__

    return dp[n]
