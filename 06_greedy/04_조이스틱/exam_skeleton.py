# =====================================================================
#  [PGS 42860] 조이스틱 - 빈칸 채우기 (4칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42860
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 6 4 -s
# =====================================================================

def solution(name):
    n = len(name)
    # TODO ① : 두 방향 중 짧은 쪽
    updown = sum(__1__ for c in name)

    move = n - 1
    for i in range(n):
        nxt = i + 1
        # TODO ② : 범위 검사 후 A 확인
        while __2__:
            nxt += 1
        tail = n - nxt
        # TODO ③④ : 어느 쪽을 두 번 지나는가
        move = min(move, __3__, __4__)

    return updown + move
