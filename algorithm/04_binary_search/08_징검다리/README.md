# 징검다리

- 출처: [PGS 43236](https://school.programmers.co.kr/learn/courses/30/lessons/43236)
- 분류: Binary Search (이분 탐색)
- 난이도: 프로그래머스 Lv.4

## 문제 요약

출발점과 도착점 사이의 바위 중 n 개를 제거한 뒤, 인접 지점 간 거리의 최솟값 중 가장 큰 값을 구합니다.

## 함수 형식

`solution(distance, rocks, n)`

- `distance`: 도착점까지 거리, `rocks`: 바위 위치, `n`: 제거할 수
- 반환: 최소 거리의 최댓값

## 예시

| 인자 | 결과 |
|---|---|
| `25, [2, 14, 11, 21, 17], 2` | `4` |
| `10, [5], 1` | `10` |

## 채점

```powershell
python check.py 4 8
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

"최소 거리를 d 이상으로 만들려면 바위를 몇 개 제거해야 하는가"를 셉니다. 직전 바위와 d 미만이면 제거합니다. 제거 수가 n 이하인 최대 d 가 답입니다. 도착점도 마지막 지점으로 포함합니다.

- 시간 O(N log N + N log D)

</details>
