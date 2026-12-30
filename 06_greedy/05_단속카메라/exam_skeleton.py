# =====================================================================
#  [PGS 42884] 단속카메라 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42884
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 6 5 -s
# =====================================================================

def solution(routes):
    camera = float("-inf")
    count = 0

    # TODO ① : 정렬 기준
    for start, end in sorted(routes, key=__1__):
        # TODO ② : 기존 카메라에 안 걸리는 차량
        if __2__:
            count += 1
            # TODO ③ : 가장 유리한 설치 위치
            camera = __3__

    return count
