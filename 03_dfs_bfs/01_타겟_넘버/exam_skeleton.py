# =====================================================================
#  [PGS 43165] 타겟 넘버 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/43165
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 3 1 -s
# =====================================================================

def solution(numbers, target):
    def dfs(i, total):
        # TODO ① : 종료 조건: 모든 수를 사용
        if __1__:
            # TODO ② : 성공이면 1가지
            return __2__
        # TODO ③ : 다른 갈래
        return dfs(i + 1, total + numbers[i]) + __3__

    return dfs(0, 0)
