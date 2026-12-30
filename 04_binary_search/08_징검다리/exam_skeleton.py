# =====================================================================
#  [PGS 43236] 징검다리 - 빈칸 채우기 (4칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/43236
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 8 -s
# =====================================================================

def solution(distance, rocks, n):
    # TODO ① : 마지막 지점도 거리 계산에 포함
    points = sorted(rocks) + [__1__]
    lo, hi = 1, distance
    answer = 0

    while lo <= hi:
        mid = (lo + hi) // 2
        removed, prev = 0, 0
        for p in points:
            # TODO ② : 너무 가까움
            if __2__:
                removed += 1
            else:
                # TODO ③ : 바위를 남기면 기준이 이동
                __3__

        # TODO ④ : 허용 범위 안
        if __4__:
            answer = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return answer
