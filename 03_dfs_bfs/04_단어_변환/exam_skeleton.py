# =====================================================================
#  [PGS 43163] 단어 변환 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/43163
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 3 4 -s
# =====================================================================

from collections import deque


def solution(begin, target, words):
    # TODO ① : 애초에 불가능한 경우
    if __1__:
        return 0

    queue = deque([(begin, 0)])
    visited = {begin}

    while queue:
        word, count = queue.popleft()
        if word == target:
            return count
        for nxt in words:
            # TODO ② : 같은 위치끼리 비교
            diff = sum(__2__)
            # TODO ③ : 변환 가능 조건
            if __3__:
                visited.add(nxt)
                queue.append((nxt, count + 1))

    return 0
