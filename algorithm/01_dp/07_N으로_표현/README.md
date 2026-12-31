# N으로 표현

- 출처: [PGS 42895](https://school.programmers.co.kr/learn/courses/30/lessons/42895)
- 분류: Dynamic Programming (동적 계획법)
- 난이도: 프로그래머스 Lv.3

## 문제 요약

숫자 N 과 사칙연산(나눗셈은 몫만)만으로 number 를 만들 때 N 의 최소 사용 횟수를 구합니다. 8 보다 크면 -1 입니다.

## 함수 형식

`solution(N, number)`

- `N`: 1 이상 9 이하
- `number`: 1 이상 32,000 이하
- 반환: 최소 사용 횟수 또는 -1

## 예시

| 인자 | 결과 |
|---|---|
| `5, 12` | `4` |
| `2, 11` | `3` |

## 채점

```powershell
python check.py 1 7
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

`dp[k]` = N 을 정확히 k 번 써서 만들 수 있는 수의 집합. 이어 붙인 수(`NN...N`)를 먼저 넣고, `dp[i]` 와 `dp[k-i]` 의 모든 쌍에 사칙연산을 적용합니다. k 를 1부터 늘리므로 처음 발견하면 최소입니다.

- 상한이 8 이라 집합 크기가 감당 가능합니다.

</details>
