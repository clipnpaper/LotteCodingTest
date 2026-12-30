# =====================================================================
#  [PGS 12909] 올바른 괄호 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/12909
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 5 2 -s
# =====================================================================

def solution(s):
    stack = []
    for ch in s:
        if ch == "(":
            stack.append(ch)
        else:
            # TODO ① : 짝이 될 여는 괄호가 없음
            if __1__:
                return False
            # TODO ② : 짝을 하나 지움
            __2__
    # TODO ③ : 남은 것이 없어야 올바름
    return __3__
