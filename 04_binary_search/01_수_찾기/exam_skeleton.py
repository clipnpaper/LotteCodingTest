# =====================================================================
#  [BOJ 1920] 수 찾기 - 빈칸 채우기 (4칸)
#  https://www.acmicpc.net/problem/1920
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 1 -s
# =====================================================================

def solution(A, queries):
    # TODO ① : 이분 탐색의 전제 조건
    arr = __1__

    def exists(x):
        # TODO ② : 마지막 인덱스
        lo, hi = 0, __2__
        # TODO ③ : 범위에 원소가 남아 있는 동안
        while __3__:
            mid = (lo + hi) // 2
            if arr[mid] == x:
                return 1
            if arr[mid] < x:
                # TODO ④ : 오른쪽 절반으로
                __4__
            else:
                hi = mid - 1
        return 0

    return [exists(q) for q in queries]
