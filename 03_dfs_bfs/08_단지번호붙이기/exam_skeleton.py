# =====================================================================
#  [BOJ 2667] 단지번호붙이기 - 빈칸 채우기 (4칸)
#  https://www.acmicpc.net/problem/2667
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 3 8 -s
# =====================================================================

def solution(grid):
    n = len(grid)
    board = [list(row) for row in grid]

    def dfs(r, c):
        # TODO ① : 문자열 비교에 주의
        if not (0 <= r < n and 0 <= c < n) or __1__:
            return 0
        # TODO ② : 방문한 집은 지운다
        __2__
        # TODO ③ : 지금 칸의 몫
        return __3__ + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)

    sizes = []
    for r in range(n):
        for c in range(n):
            if board[r][c] == "1":
                sizes.append(dfs(r, c))
    # TODO ④ : 출력 순서 조건
    return __4__
