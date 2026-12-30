# =====================================================================
#  [BOJ 1927] 최소 힙 - 정답 코드
#  난이도 : 백준 실버 2
#  https://www.acmicpc.net/problem/1927
# =====================================================================

# [흐름도]
#   ┌▶ 입력 x
#   │   ◇ x == 0 ? ├ 예   : 최솟값 pop (없으면 0) 를 결과에
#   │              └ 아니오: push
#   └────
#      ▼
#   [답] answer

# 힙
import heapq


def solution(ops):
    # 최소 힙
    heap = []
    # 출력값 모음
    answer = []
    # 연산을 순서대로
    for x in ops:
        # 꺼내기 명령
        if x == 0:
            # 비어 있으면 0
            answer.append(heapq.heappop(heap) if heap else 0)
        else:
            # 값 삽입
            heapq.heappush(heap, x)
    # 결과
    return answer
