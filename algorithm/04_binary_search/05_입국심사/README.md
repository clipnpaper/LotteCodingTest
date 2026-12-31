# 입국심사

- 출처: [PGS 43238](https://school.programmers.co.kr/learn/courses/30/lessons/43238)
- 분류: Binary Search (이분 탐색)
- 난이도: 프로그래머스 Lv.3

## 문제 요약

심사관마다 한 명을 심사하는 시간이 다릅니다. n 명이 모두 심사받는 최소 시간을 구합니다.

## 함수 형식

`solution(n, times)`

- `n`: 인원 (10억 이하), `times`: 심사관별 소요 시간
- 반환: 최소 시간

## 예시

| 인자 | 결과 |
|---|---|
| `6, [7, 10]` | `28` |
| `1, [5, 3]` | `3` |

## 채점

```powershell
python check.py 4 5
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

"T 분 안에 n 명을 처리할 수 있는가" = `sum(T // t) >= n`. 가능한 최소 T 를 찾습니다. 상한은 가장 빠른 심사관 혼자 처리하는 `min(times) * n` 입니다.

- 시간 O(M log(min·n))

</details>
