# =====================================================================
#  [PGS 42895] N으로 표현 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/42895
# =====================================================================

# [흐름도]
#   [준비] dp[k] = N 을 k 번 써서 만든 수의 집합
#      ▼
#   ┌▶ k = 1 .. 8
#   │   1) NN..N (k자리) 을 넣는다
#   │   2) i + (k-i) = k 인 모든 조합에 + - * // 적용
#   │   ◇ number 가 dp[k] 에 있는가? ── 예 ─▶ [답] k
#   └──── k 증가
#      ▼
#   [답] -1

def solution(N, number):
    # 인덱스 1~8 을 쓰므로 9칸
    dp = [set() for _ in range(9)]

    # 적게 쓰는 경우부터 확인해야 처음 찾은 k 가 최솟값
    for k in range(1, 9):
        # 예: N=5, k=3 이면 555
        dp[k].add(int(str(N) * k))

        # 왼쪽에 i 번, 오른쪽에 k-i 번 사용
        for i in range(1, k):
            # 왼쪽 값 후보
            for a in dp[i]:
                # 오른쪽 값 후보
                for b in dp[k - i]:
                    # 더하기
                    dp[k].add(a + b)
                    # 빼기 (순서가 바뀐 경우는 i 가 바뀔 때 만들어진다)
                    dp[k].add(a - b)
                    # 곱하기
                    dp[k].add(a * b)
                    # 0 으로는 나눌 수 없다
                    if b != 0:
                        # 나눗셈은 몫만 사용
                        dp[k].add(a // b)

        # 이번 횟수에서 목표를 만들었는지 확인
        if number in dp[k]:
            # 최소 사용 횟수
            return k

    # 8번 안에 만들 수 없음
    return -1
