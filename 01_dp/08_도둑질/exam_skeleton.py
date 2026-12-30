# =====================================================================
#  [PGS 42897] 도둑질 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42897
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 1 8 -s
# =====================================================================

def solution(money):
    def rob(houses):
        prev2, prev1 = 0, 0
        for m in houses:
            # TODO ① : 건너뛸까, 털까
            prev2, prev1 = prev1, __1__
        return prev1

    # TODO ②③ : 마지막 제외, 첫 집 제외
    return max(rob(__2__), rob(__3__))
