# 징검다리 건너기

- 출처: [PGS 64062](https://school.programmers.co.kr/learn/courses/30/lessons/64062)
- 분류: Binary Search (이분 탐색)

## 문제 요약

징검다리의 각 돌은 밟을 수 있는 횟수가 정해져 있고, 한 번에 최대 k 칸까지 뛸 수 있습니다. 최대 몇 명이 건널 수 있는지 구합니다.

## 함수 형식

`solution(stones, k)`

- `stones`: 돌의 숫자, `k`: 최대 점프 거리
- 반환: 건널 수 있는 최대 인원

## 예시

| 인자 | 결과 |
|---|---|
| `[2, 4, 5, 3, 2, 1, 4, 2, 5, 1], 3` | `3` |
| `[5, 5, 5], 1` | `5` |

## 채점

```powershell
python check.py 4 6
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

x 번째 사람이 건너려면 값이 x 보다 작은 돌이 k 개 연속해서는 안 됩니다. 이 조건은 x 에 대해 단조이므로 이분 탐색합니다.

- 시간 O(N log max)

</details>
