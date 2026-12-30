# 숫자 카드 2

- 출처: [BOJ 10816](https://www.acmicpc.net/problem/10816)
- 분류: Binary Search (이분 탐색)

## 문제 요약

숫자 카드들 중에서 질의한 수가 몇 장 있는지 구합니다.

## 함수 형식

`solution(cards, queries)`

- `cards`: 카드 숫자 리스트, `queries`
- 반환: 질의별 개수 리스트

## 예시

| 인자 | 결과 |
|---|---|
| `[6, 3, 2, 10, 10, 10, -10, -10, 7, 3], [10, 9, -5, 2, 3, 4, 5, -10]` | `[3, 0, 0, 1, 2, 0, 0, 2]` |
| `[1, 1, 1], [1, 2]` | `[3, 0]` |

## 채점

```powershell
python check.py 4 2
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

정렬 후 `bisect_right - bisect_left` 가 개수입니다. `list.count` 를 반복하면 시간 초과가 납니다. `Counter` 로도 풀 수 있습니다.

- 시간 O((N+M) log N)

</details>
