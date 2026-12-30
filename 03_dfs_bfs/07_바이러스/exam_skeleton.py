# =====================================================================
#  [BOJ 2606] 바이러스 - 빈칸 채우기 (4칸)
#  https://www.acmicpc.net/problem/2606
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 3 7 -s
# =====================================================================

def solution(n, links):
    graph = [[] for _ in range(n + 1)]
    for a, b in links:
        graph[a].append(b)
        graph[b].append(a)

    infected = {1}
    stack = [1]

    while stack:
        # TODO ① : 마지막에 넣은 것부터
        now = __1__
        for nxt in graph[now]:
            # TODO ② : 아직 감염 전
            if __2__:
                infected.add(nxt)
                # TODO ③ : 다음에 탐색할 곳 저장
                __3__

    # TODO ④ : 1번 자신은 제외
    return __4__
