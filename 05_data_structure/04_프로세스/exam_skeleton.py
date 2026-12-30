# =====================================================================
#  [PGS 42587] 프로세스 - 빈칸 채우기 (4칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42587
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 5 4 -s
# =====================================================================

from collections import deque


def solution(priorities, location):
    # TODO ① : (원래 위치, 우선순위) 쌍
    queue = deque(__1__)
    order = 0

    while queue:
        idx, p = queue.popleft()
        # TODO ② : 더 급한 것이 있는가
        if any(__2__):
            # TODO ③ : 뒤로 보내기
            __3__
        else:
            order += 1
            # TODO ④ : 내가 찾던 프로세스
            if __4__:
                return order
