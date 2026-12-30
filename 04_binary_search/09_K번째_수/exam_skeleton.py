# =====================================================================
#  [BOJ 1300] K번째 수 - 빈칸 채우기 (4칸)
#  https://www.acmicpc.net/problem/1300
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 9 -s
# =====================================================================

def solution(N, k):
    # TODO ① : k번째 수는 k 를 넘지 않는다
    lo, hi = 1, __1__

    while lo < hi:
        mid = (lo + hi) // 2
        # TODO ② : i행에서 mid 이하의 개수
        count = sum(__2__ for i in range(1, N + 1))
        # TODO ③ : k번째가 mid 이하에 있다
        if __3__:
            hi = mid
        else:
            # TODO ④ : 더 큰 값이 필요
            __4__

    return lo
