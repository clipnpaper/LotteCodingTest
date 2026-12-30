# =====================================================================
#  [PGS 43105] 정수 삼각형 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/43105
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 1 5 -s
# =====================================================================

def solution(triangle):
    # TODO ① : 시작은 맨 아래층의 복사본
    best = __1__

    # TODO ② : 거꾸로 도는 range
    for i in range(__2__):
        for j in range(i + 1):
            # TODO ③ : 내 값 + 더 큰 자식
            best[j] = __3__

    return best[0]
