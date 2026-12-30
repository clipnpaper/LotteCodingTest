# =====================================================================
#  [BOJ 11404] 플로이드 - 빈칸 채우기 (3칸)
#  https://www.acmicpc.net/problem/11404
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 2 4 -s
# =====================================================================

def solution(n, buses):
    INF = float("inf")
    d = [[INF] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0

    for a, b, c in buses:
        # TODO ① : 중복 노선 처리
        d[a - 1][b - 1] = __1__

    for k in range(n):
        for i in range(n):
            for j in range(n):
                # TODO ② : k 를 거치는 편이 더 싼가
                if __2__:
                    # TODO ③ : 값 갱신
                    __3__

    return [[0 if x == INF else x for x in row] for row in d]
