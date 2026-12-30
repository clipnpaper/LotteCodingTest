# =====================================================================
#  [PGS 64062] 징검다리 건너기 - 빈칸 채우기 (4칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/64062
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 6 -s
# =====================================================================

def solution(stones, k):
    def can_cross(x):
        gap = 0
        for s in stones:
            # TODO ① : x번째 사람에게는 이미 사라진 돌
            if __1__:
                gap += 1
                # TODO ② : 뛰어넘을 수 없는 간격
                if __2__:
                    return False
            else:
                # TODO ③ : 연속이 끊김
                __3__
        return True

    lo, hi = 1, max(stones)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if can_cross(mid):
            # TODO ④ : mid 명은 가능
            __4__
        else:
            hi = mid - 1
    return lo
