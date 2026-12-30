# =====================================================================
#  [PGS 42883] 큰 수 만들기 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42883
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 6 2 -s
# =====================================================================

def solution(number, k):
    stack = []
    for d in number:
        # TODO ① : 버릴 수 있는 조건 3가지
        while __1__:
            stack.pop()
            # TODO ② : 제거 기회 사용
            __2__
        stack.append(d)

    # TODO ③ : 남겨야 할 길이
    return "".join(stack[:__3__])
