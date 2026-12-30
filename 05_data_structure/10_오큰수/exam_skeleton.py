# =====================================================================
#  [BOJ 17298] 오큰수 - 빈칸 채우기 (3칸)
#  https://www.acmicpc.net/problem/17298
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 5 10 -s
# =====================================================================

def solution(arr):
    # TODO ① : 못 찾은 경우의 값으로 초기화
    answer = __1__
    stack = []

    for i, x in enumerate(arr):
        # TODO ② : x 가 오큰수가 되는 조건
        while __2__:
            # TODO ③ : 꺼내면서 답 기록
            __3__
        stack.append(i)

    return answer
