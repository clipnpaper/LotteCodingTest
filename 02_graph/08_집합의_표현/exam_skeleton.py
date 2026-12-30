# =====================================================================
#  [BOJ 1717] 집합의 표현 - 빈칸 채우기 (4칸)
#  https://www.acmicpc.net/problem/1717
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 2 8 -s
# =====================================================================

def solution(n, ops):
    parent = list(range(n + 1))

    def find(x):
        # TODO ① : 대표는 자기 자신이 부모
        while __1__:
            # TODO ② : 부모를 조부모로 당기기
            __2__
            x = parent[x]
        return x

    answer = []
    for t, a, b in ops:
        ra, rb = find(a), find(b)
        if t == 0:
            # TODO ③ : 대표끼리 연결
            parent[ra] = __3__
        else:
            # TODO ④ : 같은 집합의 조건
            answer.append("YES" if __4__ else "NO")
    return answer
