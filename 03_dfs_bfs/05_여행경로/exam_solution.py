# =====================================================================
#  [PGS 43164] 여행경로 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/43164
# =====================================================================

def solution(tickets):
    tickets = sorted(tickets)
    used = [False] * len(tickets)
    path = ["ICN"]

    def dfs():
        if len(path) == len(tickets) + 1:
            return True
        for i, (start, end) in enumerate(tickets):
            if not used[i] and start == path[-1]:
                used[i] = True
                path.append(end)
                if dfs():
                    return True  # 성공한 경로는 그대로 유지
                # 백트래킹 : 선택을 되돌린다
                used[i] = False
                path.pop()
        return False

    dfs()
    return path
