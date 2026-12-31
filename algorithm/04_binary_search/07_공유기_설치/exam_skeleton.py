# =====================================================================
#  [BOJ 2110] 공유기 설치 - 빈칸 채우기 (16칸)
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/2110
#  빈칸 : __1__ 은 TODO (1) 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 7 -s
# =====================================================================

def solution(houses, c):
    # TODO (1) : houses 의 값
    houses = __1__

    def installable(d):
        # TODO (2) : count, last 의 값
        count, last = __2__
        # TODO (3) : 무엇을 순회할까
        for h in __3__:
            # TODO (4) : 직전 공유기와 충분히 떨어졌는가
            if __4__:
                # TODO (5) : count 를 누적/갱신하는 한 줄
                __5__
                # TODO (6) : 기준 위치 갱신
                last = __6__
        # TODO (7) : 무엇을 반환할까
        return __7__

    # TODO (8) : lo, hi 의 값
    lo, hi = __8__
    # TODO (9) : 정답을 담을 변수
    answer = __9__
    # TODO (10) : 언제까지 반복할까
    while __10__:
        # TODO (11) : 범위의 가운데
        mid = __11__
        # TODO (12) : c 개를 놓을 수 있나
        if __12__:
            # TODO (13) : 정답을 담을 변수
            answer = __13__
            # TODO (14) : 탐색 범위의 시작
            lo = __14__
        else:
            # TODO (15) : 탐색 범위의 끝
            hi = __15__
    # TODO (16) : 무엇을 반환할까
    return __16__
