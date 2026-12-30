# =====================================================================
#  [PGS 42898] 등굣길 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42898
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 1 6 -s
# =====================================================================

def solution(m, n, puddles):
    MOD = 1_000_000_007
    water = {(x, y) for x, y in puddles}

    dp = [[0] * (m + 1) for _ in range(n + 1)]
    # TODO ① : 출발점의 경로 수
    dp[1][1] = __1__

    for y in range(1, n + 1):
        for x in range(1, m + 1):
            if (x, y) == (1, 1):
                continue
            # TODO ② : 지나갈 수 없는 칸인지
            if __2__:
                continue
            # TODO ③ : 위 + 왼쪽, 나머지 연산
            dp[y][x] = __3__

    return dp[n][m]
