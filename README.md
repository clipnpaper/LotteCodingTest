# 코딩 테스트 연습

| 폴더 | 내용 |
|---|---|
| [algorithm](algorithm/README.md) | Python 알고리즘 61문제 (직접 풀기, 빈칸, 정답) |
| [sql](sql/README.md) | 프로그래머스 MySQL 108문제용 테이블과 연습 데이터 |

## 알고리즘 채점

이 폴더나 `algorithm` 폴더에서 실행합니다.

```powershell
python check.py 1 1
```

## SQL 데이터베이스 만들기

```powershell
mysql -u root -p --default-character-set=utf8mb4 -e "source sql/setup.sql"
```
