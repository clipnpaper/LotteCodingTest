# =====================================================================
#  [PGS 43238] 입국심사 - 빈칸 채우기 (4칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/43238
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 5 -s
# =====================================================================

def solution(n, times):
    # TODO ① : 확실히 가능한 상한
    lo, hi = 1, __1__

    # TODO ② : 후보가 둘 이상인 동안
    while __2__:
        mid = (lo + hi) // 2
        # TODO ③ : 심사관 한 명의 처리 인원
        people = sum(__3__ for t in times)
        if people >= n:
            # TODO ④ : mid 도 정답 후보
            __4__
        else:
            lo = mid + 1

    return lo
