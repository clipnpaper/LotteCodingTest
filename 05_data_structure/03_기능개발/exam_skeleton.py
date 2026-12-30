# =====================================================================
#  [PGS 42586] 기능개발 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/42586
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 5 3 -s
# =====================================================================

def solution(progresses, speeds):
    answer = []
    release_day = 0

    for p, s in zip(progresses, speeds):
        # TODO ① : 남은 작업량을 속도로 나눠 올림
        days = __1__
        # TODO ② : 현재 배포일에 못 맞추면
        if __2__:
            release_day = days
            answer.append(1)
        else:
            # TODO ③ : 앞 기능과 함께 배포
            __3__

    return answer
