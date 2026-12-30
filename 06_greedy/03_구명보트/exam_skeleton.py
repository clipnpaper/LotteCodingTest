# =====================================================================
#  [PGS 42885] 구명보트 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42885
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 6 3 -s
# =====================================================================

def solution(people, limit):
    people = sorted(people)
    light, heavy = 0, len(people) - 1
    boats = 0

    # TODO ① : 남은 사람이 있는 동안
    while __1__:
        # TODO ② : 둘이 함께 탈 수 있는가
        if __2__:
            # TODO ③ : 가벼운 사람도 탑승
            __3__
        heavy -= 1
        boats += 1

    return boats
