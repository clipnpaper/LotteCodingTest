# K번째 수

- 출처: [BOJ 1300](https://www.acmicpc.net/problem/1300)
- 분류: Binary Search (이분 탐색)

## 문제 요약

N×N 배열의 (i, j) 값이 i×j 일 때, 이 값들을 모두 정렬한 배열의 k 번째 수를 구합니다.

## 함수 형식

`solution(N, k)`

- `N`: 10^5 이하, `k`: min(10^9, N²) 이하
- 반환: k 번째 값

## 예시

| 인자 | 결과 |
|---|---|
| `3, 7` | `6` |
| `1, 1` | `1` |

## 채점

```powershell
python check.py 4 9
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

배열을 만들 수 없으므로 "x 이하의 수가 몇 개인가"를 셉니다. i 행에는 `min(x // i, N)` 개가 있습니다. 개수가 k 이상인 가장 작은 x 가 답입니다. 정답은 항상 k 이하입니다.

- 시간 O(N log k)

</details>
