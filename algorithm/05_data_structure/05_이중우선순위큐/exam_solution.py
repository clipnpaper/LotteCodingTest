# =====================================================================
#  [PGS 42628] 이중우선순위큐 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/42628
# =====================================================================

# [흐름도]
#   [두 힙] 최소 힙 + 최대 힙(부호 반전), removed 집합
#      ▼
#   ┌▶ 명령
#   │   I  : 두 힙에 (값, 번호) 삽입
#   │   D  : 해당 힙의 삭제된 항목 정리 → 맨 위 pop → 번호를 removed 에
#   └────
#      ▼
#   [정리] 두 힙의 맨 위 청소
#      ▼
#   [답] 비었으면 [0,0], 아니면 [최대, 최소]

# 힙
import heapq


def solution(operations):
    # 같은 값을 두 방향으로 관리
    min_heap, max_heap = [], []
    # 한쪽에서 이미 삭제한 항목 번호
    removed = set()

    # 지연 삭제: 필요할 때 맨 위만 청소
    def clean(heap):
        # 맨 위가 삭제된 항목이면
        while heap and heap[0][1] in removed:
            # 버린다
            heapq.heappop(heap)

    # 명령을 번호와 함께
    for i, op in enumerate(operations):
        # 종류와 숫자 분리
        cmd, num = op.split()
        # 문자열을 정수로
        num = int(num)
        # 삽입 명령
        if cmd == "I":
            # 최소 힙에 저장
            heapq.heappush(min_heap, (num, i))
            # 최대 힙에는 음수로 저장
            heapq.heappush(max_heap, (-num, i))
        else:
            # 1 이면 최댓값, -1 이면 최솟값 삭제
            heap = max_heap if num == 1 else min_heap
            # 유효한 항목이 맨 위에 오게 한다
            clean(heap)
            # 비어 있지 않으면
            if heap:
                # 꺼내고 번호를 기록
                removed.add(heapq.heappop(heap)[1])

    # 마지막 청소
    clean(min_heap)
    # 마지막 청소
    clean(max_heap)
    # 남은 값이 없으면
    if not min_heap:
        # [0, 0]
        return [0, 0]
    # 최대 힙은 부호를 되돌린다
    return [-max_heap[0][0], min_heap[0][0]]
