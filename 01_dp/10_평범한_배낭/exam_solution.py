# =====================================================================
#  [BOJ 12865] 평범한 배낭 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/12865
# =====================================================================

# [흐름도]
#   [준비] dp[0..k] = 0
#      ▼
#   ┌▶ 물건 하나 (weight, value)
#   │  ┌▶ 용량 w 를 k 에서 weight 까지 거꾸로
#   │  │   dp[w] = max(안 담기 dp[w], 담기 dp[w-weight] + value)
#   │  └──
#   └──── 다음 물건
#      ▼
#   [답] dp[k]

def solution(k, items):
    # dp[w] : 무게 합이 w 이하일 때의 최대 가치
    dp = [0] * (k + 1)

    # 물건을 하나씩 후보에 추가
    for weight, value in items:
        # 거꾸로 돌아야 같은 물건을 두 번 담지 않는다
        for w in range(k, weight - 1, -1):
            # 담으면 남는 용량 w-weight 의 최댓값에 이 물건의 가치를 더한다
            dp[w] = max(dp[w], dp[w - weight] + value)

    # 한도 k 에서의 최대 가치
    return dp[k]
