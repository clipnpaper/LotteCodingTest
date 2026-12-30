# =====================================================================
#  [PGS 12909] 올바른 괄호 - 정답 코드
#  https://school.programmers.co.kr/learn/courses/30/lessons/12909
# =====================================================================

def solution(s):
    stack = []
    for ch in s:
        if ch == "(":
            stack.append(ch)
        else:
            if not stack:
                return False
            stack.pop()
    return not stack
