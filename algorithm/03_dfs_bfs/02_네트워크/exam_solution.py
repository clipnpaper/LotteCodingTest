# =====================================================================
#  [PGS 43162] 네트워크 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/43162
# =====================================================================

# [흐름도]
#   [준비] visited 전부 False, answer = 0
#      ▼
#   ┌▶ 컴퓨터 i
#   │   ◇ 미방문? ── 예 ─▶ dfs(i) 로 연결된 것 전부 방문, answer += 1
#   └──── 다음 컴퓨터
#      ▼
#   [답] answer
#
#   dfs(now): 방문 표시 → 연결되고 미방문인 컴퓨터로 재귀

def solution(n, computers):
    # 방문 여부
    visited = [False] * n

    # now 와 연결된 모든 컴퓨터를 방문
    def dfs(now):
        # 현재 컴퓨터 방문 표시
        visited[now] = True
        # 모든 컴퓨터를 후보로
        for nxt in range(n):
            # 연결되어 있고 아직 안 간 곳
            if computers[now][nxt] == 1 and not visited[nxt]:
                # 그곳에서 다시 탐색
                dfs(nxt)

    # 네트워크 개수
    answer = 0
    # 모든 컴퓨터를 확인
    for i in range(n):
        # 어느 네트워크에도 안 들어간 컴퓨터라면
        if not visited[i]:
            # 그 네트워크 전체를 방문 처리
            dfs(i)
            # 네트워크 1개 발견
            answer += 1
    # 전체 네트워크 수
    return answer
