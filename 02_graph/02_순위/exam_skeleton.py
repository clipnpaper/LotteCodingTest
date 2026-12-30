# =====================================================================
#  [PGS 49191] 순위 - 빈칸 채우기 (4칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/49191
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 2 2 -s
# =====================================================================

def solution(n, results):
    win = [[False] * n for _ in range(n)]
    for a, b in results:
        win[a - 1][b - 1] = True

    # TODO ① : 플로이드에서 제일 바깥에 오는 것
    for __1__ in range(n):
        for i in range(n):
            for j in range(n):
                # TODO ② : i 가 k 를, k 가 j 를
                if __2__:
                    win[i][j] = True

    answer = 0
    for i in range(n):
        # TODO ③ : 어느 방향이든 알면 됨
        known = sum(__3__ for j in range(n))
        # TODO ④ : 자신을 제외한 전원
        if known == __4__:
            answer += 1
    return answer
