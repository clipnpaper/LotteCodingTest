# =====================================================================
#  [PGS 43163] 단어 변환 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/43163
# =====================================================================

from collections import deque


def solution(begin, target, words):
    if target not in words:
        return 0

    queue = deque([(begin, 0)])  # (단어, 변환 횟수)
    visited = {begin}

    while queue:
        word, count = queue.popleft()
        if word == target:
            return count
        for nxt in words:
            # 서로 다른 글자의 개수
            diff = sum(a != b for a, b in zip(word, nxt))
            if diff == 1 and nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, count + 1))

    return 0
