# =====================================================================
#  [BOJ 12015] 가장 긴 증가하는 부분 수열 2 - 빈칸 채우기 (3칸)
#  https://www.acmicpc.net/problem/12015
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 10 -s
# =====================================================================

from bisect import bisect_left


def solution(arr):
    tails = []

    for x in arr:
        # TODO ① : x 이상이 처음 나오는 위치
        i = __1__
        # TODO ② : x 가 가장 큰 경우
        if __2__:
            # TODO ③ : 수열 길이 증가
            __3__
        else:
            tails[i] = x

    return len(tails)
