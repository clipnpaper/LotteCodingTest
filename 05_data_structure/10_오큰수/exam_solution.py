# =====================================================================
#  [BOJ 17298] 오큰수 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/17298
# =====================================================================

# [흐름도]
#   [준비] answer = -1, 빈 스택(인덱스)
#      ▼
#   ┌▶ i 번째 값 x
#   │   ┌▶ 스택 맨 위 값 < x 인 동안
#   │   │     pop 한 자리의 오큰수 = x
#   │   └──
#   │   i push
#   └────
#      ▼
#   [답] answer (남은 자리는 -1)

def solution(arr):
    # 기본값은 '없음'
    answer = [-1] * len(arr)
    # 아직 오큰수를 못 찾은 위치
    stack = []

    # 왼쪽부터
    for i, x in enumerate(arr):
        # x 가 대기 중인 값보다 크면
        while stack and arr[stack[-1]] < x:
            # x 가 그 위치의 첫 번째 큰 수
            answer[stack.pop()] = x
        # 현재 위치도 대기
        stack.append(i)

    # 결과
    return answer
