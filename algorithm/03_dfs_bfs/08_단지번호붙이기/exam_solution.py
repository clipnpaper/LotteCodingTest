# =====================================================================
#  [BOJ 2667] 단지번호붙이기 - 정답 코드
#  난이도 : 백준 실버 1
#  https://www.acmicpc.net/problem/2667
# =====================================================================

# [흐름도]
#   [준비] 지도를 수정 가능한 리스트로
#      ▼
#   ┌▶ 모든 칸 확인
#   │   ◇ 집("1")인가? ── 예 ─▶ dfs 로 단지 크기를 세어 저장
#   └────
#      ▼
#   [답] 크기 오름차순
#
#   dfs(r, c): 밖이거나 집 아님 → 0
#              아니면 "0"으로 지우고 1 + 네 방향 dfs

def solution(grid):
    # 지도 크기
    n = len(grid)
    # 문자열은 수정할 수 없어 리스트로 변환
    board = [list(row) for row in grid]

    # (r, c) 가 속한 단지의 남은 집 수
    def dfs(r, c):
        # 지도 밖이거나 집이 아니면
        if not (0 <= r < n and 0 <= c < n) or board[r][c] != "1":
            # 셀 것이 없다
            return 0
        # 다시 세지 않도록 지운다
        board[r][c] = "0"
        # 자신 1 + 상하좌우로 이어진 집 수
        return 1 + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)

    # 단지별 크기
    sizes = []
    # 모든 행
    for r in range(n):
        # 모든 열
        for c in range(n):
            # 아직 세지 않은 집 = 새 단지
            if board[r][c] == "1":
                # 단지 전체 크기를 저장
                sizes.append(dfs(r, c))
    # 오름차순 정렬
    return sorted(sizes)
