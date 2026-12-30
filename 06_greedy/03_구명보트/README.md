# 구명보트

- 출처: [PGS 42885](https://school.programmers.co.kr/learn/courses/30/lessons/42885)
- 분류: Greedy (그리디)
- 난이도: 프로그래머스 Lv.2

## 문제 요약

보트에는 최대 2명, 무게 제한 limit 까지 탑니다. 모두 구출하는 최소 보트 수를 구합니다.

## 함수 형식

`solution(people, limit)`

- `people`: 몸무게 리스트, `limit`
- 반환: 보트 수

## 예시

| 인자 | 결과 |
|---|---|
| `[70, 50, 80, 50], 100` | `3` |
| `[70, 80, 50], 100` | `3` |

## 채점

```powershell
python check.py 6 3
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

정렬 후 투 포인터. 가장 무거운 사람은 반드시 보트 하나를 쓰고, 가능하면 가장 가벼운 사람을 함께 태웁니다.

- 시간 O(n log n)

</details>
