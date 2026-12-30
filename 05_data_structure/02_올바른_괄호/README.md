# 올바른 괄호

- 출처: [PGS 12909](https://school.programmers.co.kr/learn/courses/30/lessons/12909)
- 분류: Data Structure (스택, 큐, 해시, 힙)
- 난이도: 프로그래머스 Lv.2

## 문제 요약

'(' 와 ')' 로 이루어진 문자열의 괄호 짝이 올바른지 판별합니다.

## 함수 형식

`solution(s)`

- `s`: 괄호 문자열
- 반환: True / False

## 예시

| 인자 | 결과 |
|---|---|
| `"()()"` | `True` |
| `"(())()"` | `True` |

## 채점

```powershell
python check.py 5 2
```

빈칸 파일은 뒤에 `-s`, 정답 파일은 `-a` 를 붙입니다.

## 해설

<details>
<summary>펼쳐 보기 (먼저 스스로 풀어 보세요)</summary>

여는 괄호는 push, 닫는 괄호는 pop 합니다. 꺼낼 것이 없거나 마지막에 남아 있으면 실패입니다.

- 시간 O(n)

</details>
