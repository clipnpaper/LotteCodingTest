# =====================================================================
#  [BOJ 1931] 회의실 배정 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/1931
# =====================================================================

# [흐름도]
#   [정렬] (끝, 시작) 순
#      ▼
#   ┌▶ 회의 (start, end)
#   │   ◇ start >= 마지막 끝 ? ── 예 ─▶ 선택, 마지막 끝 = end
#   └────
#      ▼
#   [답] count

def solution(meetings):
    # 빨리 끝나는 회의부터, 같으면 빨리 시작하는 것부터
    ordered = sorted(meetings, key=lambda m: (m[1], m[0]))
    # 선택 수, 마지막 회의의 종료 시각
    count, last_end = 0, 0

    # 정렬 순서대로
    for start, end in ordered:
        # 겹치지 않으면
        if start >= last_end:
            # 선택
            count += 1
            # 종료 시각 갱신
            last_end = end

    # 최대 회의 수
    return count
