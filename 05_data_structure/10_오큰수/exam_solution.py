# =====================================================================
#  [BOJ 17298] 오큰수 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/17298
# =====================================================================

def solution(arr):
    answer = [-1] * len(arr)
    stack = []  # 오큰수를 기다리는 인덱스

    for i, x in enumerate(arr):
        while stack and arr[stack[-1]] < x:
            answer[stack.pop()] = x
        stack.append(i)

    return answer
