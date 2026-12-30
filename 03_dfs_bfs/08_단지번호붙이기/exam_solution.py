# =====================================================================
#  [BOJ 2667] 단지번호붙이기 - 정답 코드
#  난이도 : 백준 실버 1
#  https://www.acmicpc.net/problem/2667
# =====================================================================

def solution(grid):
    n = len(grid)
    board = [list(row) for row in grid]

    def dfs(r, c):
        # 범위를 벗어났거나 집이 아니면 0
        if not (0 <= r < n and 0 <= c < n) or board[r][c] != "1":
            return 0
        board[r][c] = "0"
        return 1 + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)

    sizes = []
    for r in range(n):
        for c in range(n):
            if board[r][c] == "1":
                sizes.append(dfs(r, c))
    return sorted(sizes)
