# =====================================================================
#  [PGS 42862] 체육복 - 빈칸 채우기 (4칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42862
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 6 1 -s
# =====================================================================

def solution(n, lost, reserve):
    # TODO ① : 집합 차
    real_lost = __1__
    real_reserve = set(reserve) - set(lost)

    # TODO ② : 번호 순서대로
    for r in __2__:
        if r - 1 in real_lost:
            # TODO ③ : 빌렸으니 목록에서 제거
            __3__
        elif r + 1 in real_lost:
            real_lost.remove(r + 1)

    # TODO ④ : 전체에서 못 듣는 학생 제외
    return __4__
