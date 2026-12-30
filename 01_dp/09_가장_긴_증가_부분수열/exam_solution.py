# =====================================================================
#  [BOJ 11053] 가장 긴 증가하는 부분 수열 - 정답 코드
#  난이도 : 백준 실버 2
#  https://www.acmicpc.net/problem/11053
# =====================================================================

def solution(arr):
    n = len(arr)
    dp = [1] * n

    for i in range(n):
        for j in range(i):
            # 앞의 값이 더 작으면 그 수열 뒤에 arr[i] 를 붙일 수 있다
            if arr[j] < arr[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)
