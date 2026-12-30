# =====================================================================
#  [BOJ 2110] 공유기 설치 - 빈칸 채우기 (3칸)
#  https://www.acmicpc.net/problem/2110
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 7 -s
# =====================================================================

def solution(houses, c):
    houses = sorted(houses)

    def installable(d):
        count, last = 1, houses[0]
        for h in houses[1:]:
            # TODO ① : 직전 공유기와 충분히 떨어졌는가
            if __1__:
                count += 1
                # TODO ② : 기준 위치 갱신
                __2__
        return count

    lo, hi = 1, houses[-1] - houses[0]
    answer = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        # TODO ③ : c 개를 놓을 수 있나
        if __3__:
            answer = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return answer
