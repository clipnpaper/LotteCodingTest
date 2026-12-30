# =====================================================================
#  [BOJ 1654] 랜선 자르기 - 빈칸 채우기 (4칸)
#  https://www.acmicpc.net/problem/1654
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 3 -s
# =====================================================================

def solution(cables, n):
    # TODO ① : 길이의 최소와 최대
    lo, hi = __1__
    answer = 0

    while lo <= hi:
        mid = (lo + hi) // 2
        # TODO ② : 랜선 하나에서 나오는 개수
        count = sum(__2__ for c in cables)
        # TODO ③ : 조건 만족?
        if __3__:
            answer = mid
            # TODO ④ : 더 긴 쪽 탐색
            __4__
        else:
            hi = mid - 1

    return answer
