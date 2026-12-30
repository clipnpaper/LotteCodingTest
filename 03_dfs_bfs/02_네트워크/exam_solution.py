# =====================================================================
#  [PGS 43162] 네트워크 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/43162
# =====================================================================

def solution(n, computers):
    visited = [False] * n

    def dfs(now):
        visited[now] = True  # 들어오자마자 방문 표시
        for nxt in range(n):
            if computers[now][nxt] == 1 and not visited[nxt]:
                dfs(nxt)

    answer = 0
    for i in range(n):
        if not visited[i]:
            dfs(i)
            answer += 1
    return answer
