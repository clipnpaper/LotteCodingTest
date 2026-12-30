# =====================================================================
#  [BOJ 11657] 타임머신 - 빈칸 채우기 (3칸)
#  https://www.acmicpc.net/problem/11657
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 2 10 -s
# =====================================================================

def solution(n, edges):
    INF = float("inf")
    dist = [INF] * (n + 1)
    dist[1] = 0

    # TODO ① : n-1번 완화 + 사이클 검사 1번
    for i in range(__1__):
        updated = False
        for a, b, c in edges:
            # TODO ② : 도달 가능 + 더 빠름
            if __2__:
                dist[b] = dist[a] + c
                updated = True
                # TODO ③ : 마지막 반복에서도 줄어들면?
                if __3__:
                    return -1
        if not updated:
            break

    return [d if d != INF else -1 for d in dist[2:]]
