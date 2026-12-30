# =====================================================================
#  [PGS 43164] 여행경로 - 빈칸 채우기 (4칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/43164
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 3 5 -s
# =====================================================================

def solution(tickets):
    # TODO ① : 사전순 우선
    tickets = __1__
    used = [False] * len(tickets)
    path = ["ICN"]

    def dfs():
        # TODO ② : 공항 수는 티켓 수보다 몇 개?
        if len(path) == __2__:
            return True
        for i, (start, end) in enumerate(tickets):
            if not used[i] and start == path[-1]:
                used[i] = True
                path.append(end)
                if dfs():
                    return True
                # TODO ③ : 티켓 반납
                __3__
                # TODO ④ : 경로에서 제거
                __4__
        return False

    dfs()
    return path
