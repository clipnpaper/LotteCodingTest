# =====================================================================
#  [PGS 43162] 네트워크 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/43162
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 3 2 -s
# =====================================================================

def solution(n, computers):
    visited = [False] * n

    def dfs(now):
        visited[now] = True
        for nxt in range(n):
            # TODO ① : 연결되어 있고 처음 가는 곳
            if __1__:
                # TODO ② : 더 깊이 들어가기
                __2__

    answer = 0
    for i in range(n):
        # TODO ③ : 새 덩어리의 시작점
        if __3__:
            dfs(i)
            answer += 1
    return answer
