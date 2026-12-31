# 프로세스

- 출처: [PGS 42587](https://school.programmers.co.kr/learn/courses/30/lessons/42587)
- 분류: Data Structure (스택, 큐, 해시, 힙)
- 난이도: 프로그래머스 Lv.2

## 문제 요약

큐의 맨 앞 프로세스보다 우선순위가 높은 것이 있으면 뒤로 보내고, 없으면 실행합니다. location 위치의 프로세스가 몇 번째로 실행되는지 구합니다.

## 함수 형식

`solution(priorities, location)`

- `priorities`: 우선순위 리스트, `location`: 0부터 시작하는 위치
- 반환: 실행 순번

## 예시

| 인자 | 결과 |
|---|---|
| `[2, 1, 3, 2], 2` | `1` |
| `[1, 1, 9, 1, 1, 1], 0` | `5` |

## 채점

```powershell
python check.py 5 4
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

(원래 위치, 우선순위)를 큐에 넣고 그대로 시뮬레이션합니다.

- 시간 O(n²) (n ≤ 100)

</details>
