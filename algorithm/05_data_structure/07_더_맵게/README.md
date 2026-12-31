# 더 맵게

- 출처: [PGS 42626](https://school.programmers.co.kr/learn/courses/30/lessons/42626)
- 분류: Data Structure (스택, 큐, 해시, 힙)
- 난이도: 프로그래머스 Lv.2

## 문제 요약

가장 맵지 않은 두 음식을 `첫째 + 둘째×2` 로 섞기를 반복해 모든 음식의 지수를 K 이상으로 만드는 최소 횟수를 구합니다.

## 함수 형식

`solution(scoville, K)`

- `scoville`: 지수 리스트, `K`
- 반환: 섞은 횟수, 불가능하면 -1

## 예시

| 인자 | 결과 |
|---|---|
| `[1, 2, 3, 9, 10, 12], 7` | `2` |
| `[1, 1], 10` | `-1` |

## 채점

```powershell
python check.py 5 7
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

매번 최솟값 두 개가 필요하므로 최소 힙을 씁니다. 매번 정렬하면 시간 초과입니다.

- 시간 O(n log n)

</details>
