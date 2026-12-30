# =====================================================================
#  [PGS 42883] 큰 수 만들기 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42883
# =====================================================================

def solution(number, k):
    stack = []
    for d in number:
        # 앞자리에 더 큰 수가 오도록 작은 수를 버린다
        while k > 0 and stack and stack[-1] < d:
            stack.pop()
            k -= 1
        stack.append(d)

    # 내림차순이라 덜 지웠다면 뒤에서 자른다
    return "".join(stack[:len(stack) - k])
