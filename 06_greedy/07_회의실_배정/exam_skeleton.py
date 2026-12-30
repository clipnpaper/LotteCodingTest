# =====================================================================
#  [BOJ 1931] 회의실 배정 - 빈칸 채우기 (3칸)
#  https://www.acmicpc.net/problem/1931
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 6 7 -s
# =====================================================================

def solution(meetings):
    # TODO ① : 1순위, 2순위 기준
    ordered = sorted(meetings, key=__1__)
    count, last_end = 0, 0

    for start, end in ordered:
        # TODO ② : 겹치지 않는 조건 (같아도 가능)
        if __2__:
            count += 1
            # TODO ③ : 기준 갱신
            __3__

    return count
