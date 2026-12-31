# 전화번호 목록

- 출처: [PGS 42577](https://school.programmers.co.kr/learn/courses/30/lessons/42577)
- 분류: Data Structure (스택, 큐, 해시, 힙)
- 난이도: 프로그래머스 Lv.2

## 문제 요약

전화번호 중 어떤 번호가 다른 번호의 접두어이면 False, 아니면 True 를 반환합니다.

## 함수 형식

`solution(phone_book)`

- `phone_book`: 번호 문자열 리스트 (중복 없음)
- 반환: True / False

## 예시

| 인자 | 결과 |
|---|---|
| `["119", "97674223", "1195524421"]` | `False` |
| `["123", "456", "789"]` | `True` |

## 채점

```powershell
python check.py 5 1
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

번호를 집합(해시)에 넣고, 각 번호의 모든 접두어가 집합에 있는지 확인합니다.

- 시간 O(N·L)

</details>
