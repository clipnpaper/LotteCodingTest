# =====================================================================
#  [PGS 43164] 여행경로 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/43164
# =====================================================================

# [흐름도]
#   [정렬] 티켓 사전순, path=["ICN"]
#      ▼
#   dfs():
#      ◇ path 길이 == 티켓 수+1 ? ── 예 ─▶ 성공
#      ┌▶ 티켓 i
#      │   ◇ 미사용 & 출발지 == path 끝 ?
#      │      사용 → path 에 도착지 추가 → dfs()
#      │        ├ 성공: 그대로 올라감
#      │        └ 실패: 사용 취소, path 에서 제거 (백트래킹)
#      └──
#      실패 반환
#      ▼
#   [답] path

def solution(tickets):
    # 정렬해 두면 먼저 찾은 경로가 사전순으로 가장 앞선다
    tickets = sorted(tickets)
    # 티켓 사용 여부
    used = [False] * len(tickets)
    # 출발은 항상 인천
    path = ["ICN"]

    # 남은 티켓으로 경로를 완성할 수 있으면 True
    def dfs():
        # 공항 수는 티켓 수보다 하나 많다
        if len(path) == len(tickets) + 1:
            # 모든 티켓 사용 성공
            return True
        # 정렬된 순서로 티켓 확인
        for i, (start, end) in enumerate(tickets):
            # 안 썼고 현재 공항에서 출발하는 티켓
            if not used[i] and start == path[-1]:
                # 티켓 사용
                used[i] = True
                # 도착 공항으로 이동
                path.append(end)
                # 이어서 탐색
                if dfs():
                    # 성공하면 경로를 유지한 채 끝
                    return True
                # 막다른 길이므로 티켓을 되돌린다
                used[i] = False
                # 이동도 취소
                path.pop()
        # 어떤 티켓으로도 완성 불가
        return False

    # 탐색 시작
    dfs()
    # 완성된 경로
    return path
