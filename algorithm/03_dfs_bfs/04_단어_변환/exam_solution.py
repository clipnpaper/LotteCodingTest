# =====================================================================
#  [PGS 43163] 단어 변환 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/43163
# =====================================================================

# [흐름도]
#   ◇ target 이 words 에 없는가? ── 예 ──▶ [답] 0
#      ▼
#   [큐] (begin, 0)
#      ▼
#   ┌▶ (word, count) 꺼냄
#   │   ◇ word == target ? ── 예 ──▶ [답] count
#   │   words 중 '한 글자 차이 & 미방문' 을 (단어, count+1) 로 추가
#   └──── 큐가 빌 때까지
#      ▼
#   [답] 0

# BFS 큐
from collections import deque


def solution(begin, target, words):
    # 목표 단어가 목록에 없으면
    if target not in words:
        # 만들 수 없다
        return 0

    # (현재 단어, 변환 횟수)
    queue = deque([(begin, 0)])
    # 이미 큐에 넣은 단어
    visited = {begin}

    # 후보가 있는 동안
    while queue:
        # 횟수가 적은 단어부터
        word, count = queue.popleft()
        # 목표에 도달
        if word == target:
            # 처음 도달한 횟수가 최소
            return count
        # 바꿔 볼 수 있는 단어 확인
        for nxt in words:
            # 같은 자리의 글자를 비교해 다른 개수를 센다
            diff = sum(a != b for a, b in zip(word, nxt))
            # 정확히 한 글자만 다르고 처음 쓰는 단어
            if diff == 1 and nxt not in visited:
                # 방문 표시
                visited.add(nxt)
                # 한 번 더 변환한 상태로 추가
                queue.append((nxt, count + 1))

    # 끝까지 못 찾음
    return 0
