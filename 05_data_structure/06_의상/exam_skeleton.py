# =====================================================================
#  [PGS 42578] 의상 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42578
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 5 6 -s
# =====================================================================

def solution(clothes):
    count = {}
    for _, kind in clothes:
        # TODO ① : 키가 없을 때의 기본값
        count[kind] = __1__

    answer = 1
    for c in count.values():
        # TODO ② : 안 입는 선택지 포함
        answer *= __2__

    # TODO ③ : 전부 안 입는 경우 제외
    return __3__
