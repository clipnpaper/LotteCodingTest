# =====================================================================
#  [PGS 42884] 단속카메라 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/42884
# =====================================================================

# [흐름도]
#   [정렬] 진출 지점 순
#      ▼
#   ┌▶ 차량 (start, end)
#   │   ◇ start > 마지막 카메라 ? ── 예 ─▶ end 에 새 카메라
#   └────
#      ▼
#   [답] count

def solution(routes):
    # 아직 카메라 없음
    camera = float("-inf")
    # 카메라 수
    count = 0

    # 먼저 나가는 차량부터
    for start, end in sorted(routes, key=lambda r: r[1]):
        # 기존 카메라를 지나지 않는 차량
        if start > camera:
            # 카메라 추가
            count += 1
            # 이 차량의 끝에 두면 뒤 차량을 가장 많이 잡는다
            camera = end

    # 최소 카메라 수
    return count
