# SQL 연습 (프로그래머스 MySQL 108문제)

문제 풀이와 정답 제출은 프로그래머스에서 하고, 여기서는 같은 이름의 테이블에 쿼리를 미리 실행해 봅니다.

## 1. 데이터베이스 만들기

프로젝트 최상위 폴더에서 실행하면 MySQL root 비밀번호를 물어봅니다.

```powershell
mysql -u root -p --default-character-set=utf8mb4 -e "source sql/setup.sql"
```

MySQL Workbench 를 쓴다면 `sql/setup.sql` 을 열고 전체 실행(번개 아이콘)하면 됩니다.

`programmers_practice` 데이터베이스에 테이블 44개가 만들어집니다. 다시 실행하면 처음 상태로 돌아갑니다.

## 2. 쿼리 실행하기

```powershell
mysql -u root -p --default-character-set=utf8mb4 programmers_practice
```

Workbench 에서는 `USE programmers_practice;` 를 먼저 실행합니다.

## 알아 둘 점

- 데이터는 연습용으로 만든 가짜 데이터라 **프로그래머스의 결과와 값이 다릅니다.** 정답 여부는 프로그래머스에 제출해 확인하세요.
- 테이블과 컬럼 이름은 문제 설명을 따랐습니다. 타입은 MySQL 에 맞게 정했습니다(`NUMBER` 는 `INT` 또는 `DECIMAL`). `ITEM_INFO.RARITY` 는 설명에는 `INTEGER` 로 되어 있지만 값이 'RARE' 같은 문자라 `VARCHAR` 입니다.
- 유실 기록을 찾는 문제가 있어 외래 키는 걸지 않았습니다.

## 문제 목록


### SELECT (33문제)

| 문제 | Lv | 테이블 | 완료 |
|---|---|---|---|
| [모든 레코드 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/59034?language=mysql) | 1 | `ANIMAL_INS` | ☐ |
| [역순 정렬하기](https://school.programmers.co.kr/learn/courses/30/lessons/59035?language=mysql) | 1 | `ANIMAL_INS` | ☐ |
| [아픈 동물 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/59036?language=mysql) | 1 | `ANIMAL_INS` | ☐ |
| [어린 동물 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/59037?language=mysql) | 1 | `ANIMAL_INS` | ☐ |
| [동물의 아이디와 이름](https://school.programmers.co.kr/learn/courses/30/lessons/59403?language=mysql) | 1 | `ANIMAL_INS` | ☐ |
| [여러 기준으로 정렬하기](https://school.programmers.co.kr/learn/courses/30/lessons/59404?language=mysql) | 1 | `ANIMAL_INS` | ☐ |
| [상위 n개 레코드](https://school.programmers.co.kr/learn/courses/30/lessons/59405?language=mysql) | 1 | `ANIMAL_INS` | ☐ |
| [강원도에 위치한 생산공장 목록 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/131112?language=mysql) | 1 | `FOOD_FACTORY` | ☐ |
| [조건에 맞는 회원수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/131535?language=mysql) | 1 | `USER_INFO` | ☐ |
| [12세 이하인 여자 환자 목록 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/132201?language=mysql) | 1 | `PATIENT` | ☐ |
| [흉부외과 또는 일반외과 의사 목록 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/132203?language=mysql) | 1 | `DOCTOR` | ☐ |
| [인기있는 아이스크림](https://school.programmers.co.kr/learn/courses/30/lessons/133024?language=mysql) | 1 | `FIRST_HALF` | ☐ |
| [과일로 만든 아이스크림 고르기](https://school.programmers.co.kr/learn/courses/30/lessons/133025?language=mysql) | 1 | `FIRST_HALF`, `ICECREAM_INFO` | ☐ |
| [조건에 맞는 도서 리스트 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/144853?language=mysql) | 1 | `BOOK` | ☐ |
| [평균 일일 대여 요금 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/151136?language=mysql) | 1 | `CAR_RENTAL_COMPANY_CAR` | ☐ |
| [조건에 부합하는 중고거래 댓글 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/164673?language=mysql) | 1 | `USED_GOODS_BOARD`, `USED_GOODS_REPLY` | ☐ |
| [Python 개발자 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/276013?language=mysql) | 1 | `DEVELOPER_INFOS` | ☐ |
| [잔챙이 잡은 수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/293258?language=mysql) | 1 | `FISH_INFO` | ☐ |
| [가장 큰 물고기 10마리 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/298517?language=mysql) | 1 | `FISH_INFO` | ☐ |
| [특정 형질을 가지는 대장균 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/301646?language=mysql) | 1 | `ECOLI_DATA` | ☐ |
| [3월에 태어난 여성 회원 목록 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/131120?language=mysql) | 2 | `MEMBER_PROFILE` | ☐ |
| [재구매가 일어난 상품과 회원 리스트 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/131536?language=mysql) | 2 | `ONLINE_SALE` | ☐ |
| [업그레이드 된 아이템 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/273711?language=mysql) | 2 | `ITEM_INFO`, `ITEM_TREE` | ☐ |
| [조건에 맞는 개발자 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/276034?language=mysql) | 2 | `SKILLCODES`, `DEVELOPERS` | ☐ |
| [특정 물고기를 잡은 총 수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/298518?language=mysql) | 2 | `FISH_INFO`, `FISH_NAME_INFO` | ☐ |
| [부모의 형질을 모두 가지는 대장균 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/301647?language=mysql) | 2 | `ECOLI_DATA` | ☐ |
| [대장균들의 자식의 수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/299305?language=mysql) | 3 | `ECOLI_DATA` | ☐ |
| [대장균의 크기에 따라 분류하기 1](https://school.programmers.co.kr/learn/courses/30/lessons/299307?language=mysql) | 3 | `ECOLI_DATA` | ☐ |
| [대장균의 크기에 따라 분류하기 2](https://school.programmers.co.kr/learn/courses/30/lessons/301649?language=mysql) | 3 | `ECOLI_DATA` | ☐ |
| [서울에 위치한 식당 목록 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/131118?language=mysql) | 4 | `REST_INFO`, `REST_REVIEW` | ☐ |
| [오프라인/온라인 판매 데이터 통합하기](https://school.programmers.co.kr/learn/courses/30/lessons/131537?language=mysql) | 4 | `ONLINE_SALE`, `OFFLINE_SALE` | ☐ |
| [특정 세대의 대장균 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/301650?language=mysql) | 4 | `ECOLI_DATA` | ☐ |
| [멸종위기의 대장균 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/301651?language=mysql) | 5 | `ECOLI_DATA` | ☐ |

### SUM, MAX, MIN (10문제)

| 문제 | Lv | 테이블 | 완료 |
|---|---|---|---|
| [최댓값 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/59415?language=mysql) | 1 | `ANIMAL_INS` | ☐ |
| [가장 비싼 상품 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/131697?language=mysql) | 1 | `PRODUCT` | ☐ |
| [잡은 물고기 중 가장 큰 물고기의 길이 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/298515?language=mysql) | 1 | `FISH_INFO` | ☐ |
| [최솟값 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/59038?language=mysql) | 2 | `ANIMAL_INS` | ☐ |
| [동물 수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/59406?language=mysql) | 2 | `ANIMAL_INS` | ☐ |
| [중복 제거하기](https://school.programmers.co.kr/learn/courses/30/lessons/59408?language=mysql) | 2 | `ANIMAL_INS` | ☐ |
| [가격이 제일 비싼 식품의 정보 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/131115?language=mysql) | 2 | `FOOD_PRODUCT` | ☐ |
| [조건에 맞는 아이템들의 가격의 총합 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/273709?language=mysql) | 2 | `ITEM_INFO` | ☐ |
| [연도별 대장균 크기의 편차 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/299310?language=mysql) | 2 | `ECOLI_DATA` | ☐ |
| [물고기 종류 별 대어 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/293261?language=mysql) | 3 | `FISH_INFO`, `FISH_NAME_INFO` | ☐ |

### GROUP BY (24문제)

| 문제 | Lv | 테이블 | 완료 |
|---|---|---|---|
| [고양이와 개는 몇 마리 있을까](https://school.programmers.co.kr/learn/courses/30/lessons/59040?language=mysql) | 2 | `ANIMAL_INS` | ☐ |
| [동명 동물 수 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/59041?language=mysql) | 2 | `ANIMAL_INS` | ☐ |
| [입양 시각 구하기(1)](https://school.programmers.co.kr/learn/courses/30/lessons/59412?language=mysql) | 2 | `ANIMAL_OUTS` | ☐ |
| [가격대 별 상품 개수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/131530?language=mysql) | 2 | `PRODUCT` | ☐ |
| [진료과별 총 예약 횟수 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/132202?language=mysql) | 2 | `APPOINTMENT` | ☐ |
| [성분으로 구분한 아이스크림 총 주문량](https://school.programmers.co.kr/learn/courses/30/lessons/133026?language=mysql) | 2 | `FIRST_HALF`, `ICECREAM_INFO` | ☐ |
| [자동차 종류 별 특정 옵션이 포함된 자동차 수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/151137?language=mysql) | 2 | `CAR_RENTAL_COMPANY_CAR` | ☐ |
| [조건에 맞는 사원 정보 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/284527?language=mysql) | 2 | `HR_DEPARTMENT`, `HR_EMPLOYEES`, `HR_GRADE` | ☐ |
| [노선별 평균 역 사이 거리 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/284531?language=mysql) | 2 | `SUBWAY_DISTANCE` | ☐ |
| [물고기 종류 별 잡은 수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/293257?language=mysql) | 2 | `FISH_INFO`, `FISH_NAME_INFO` | ☐ |
| [월별 잡은 물고기 수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/293260?language=mysql) | 2 | `FISH_INFO` | ☐ |
| [즐겨찾기가 가장 많은 식당 정보 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/131123?language=mysql) | 3 | `REST_INFO` | ☐ |
| [카테고리 별 도서 판매량 집계하기](https://school.programmers.co.kr/learn/courses/30/lessons/144855?language=mysql) | 3 | `BOOK`, `BOOK_SALES` | ☐ |
| [대여 횟수가 많은 자동차들의 월별 대여 횟수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/151139?language=mysql) | 3 | `CAR_RENTAL_COMPANY_RENTAL_HISTORY` | ☐ |
| [자동차 대여 기록에서 대여중 / 대여 가능 여부 구분하기](https://school.programmers.co.kr/learn/courses/30/lessons/157340?language=mysql) | 3 | `CAR_RENTAL_COMPANY_RENTAL_HISTORY` | ☐ |
| [조건에 맞는 사용자와 총 거래금액 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/164668?language=mysql) | 3 | `USED_GOODS_USER`, `USED_GOODS_BOARD` | ☐ |
| [부서별 평균 연봉 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/284529?language=mysql) | 3 | `HR_DEPARTMENT`, `HR_EMPLOYEES` | ☐ |
| [특정 조건을 만족하는 물고기별 수와 최대 길이 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/298519?language=mysql) | 3 | `FISH_INFO` | ☐ |
| [입양 시각 구하기(2)](https://school.programmers.co.kr/learn/courses/30/lessons/59413?language=mysql) | 4 | `ANIMAL_OUTS` | ☐ |
| [식품분류별 가장 비싼 식품의 정보 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/131116?language=mysql) | 4 | `FOOD_PRODUCT` | ☐ |
| [년, 월, 성별 별 상품 구매 회원 수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/131532?language=mysql) | 4 | `USER_INFO`, `ONLINE_SALE` | ☐ |
| [저자 별 카테고리 별 매출액 집계하기](https://school.programmers.co.kr/learn/courses/30/lessons/144856?language=mysql) | 4 | `AUTHOR`, `BOOK`, `BOOK_SALES` | ☐ |
| [언어별 개발자 분류하기](https://school.programmers.co.kr/learn/courses/30/lessons/276036?language=mysql) | 4 | `SKILLCODES`, `DEVELOPERS` | ☐ |
| [연간 평가점수에 해당하는 평가 등급 및 성과금 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/284528?language=mysql) | 4 | `HR_DEPARTMENT`, `HR_EMPLOYEES`, `HR_GRADE` | ☐ |

### IS NULL (8문제)

| 문제 | Lv | 테이블 | 완료 |
|---|---|---|---|
| [이름이 없는 동물의 아이디](https://school.programmers.co.kr/learn/courses/30/lessons/59039?language=mysql) | 1 | `ANIMAL_INS` | ☐ |
| [이름이 있는 동물의 아이디](https://school.programmers.co.kr/learn/courses/30/lessons/59407?language=mysql) | 1 | `ANIMAL_INS` | ☐ |
| [경기도에 위치한 식품창고 목록 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/131114?language=mysql) | 1 | `FOOD_WAREHOUSE` | ☐ |
| [나이 정보가 없는 회원 수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/131528?language=mysql) | 1 | `USER_INFO` | ☐ |
| [잡은 물고기의 평균 길이 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/293259?language=mysql) | 1 | `FISH_INFO` | ☐ |
| [NULL 처리하기](https://school.programmers.co.kr/learn/courses/30/lessons/59410?language=mysql) | 2 | `ANIMAL_INS` | ☐ |
| [ROOT 아이템 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/273710?language=mysql) | 2 | `ITEM_INFO`, `ITEM_TREE` | ☐ |
| [업그레이드 할 수 없는 아이템 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/273712?language=mysql) | 3 | `ITEM_INFO`, `ITEM_TREE` | ☐ |

### JOIN (12문제)

| 문제 | Lv | 테이블 | 완료 |
|---|---|---|---|
| [상품 별 오프라인 매출 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/131533?language=mysql) | 2 | `PRODUCT`, `OFFLINE_SALE` | ☐ |
| [조건에 맞는 도서와 저자 리스트 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/144854?language=mysql) | 2 | `AUTHOR`, `BOOK` | ☐ |
| [없어진 기록 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/59042?language=mysql) | 3 | `ANIMAL_INS`, `ANIMAL_OUTS` | ☐ |
| [있었는데요 없었습니다](https://school.programmers.co.kr/learn/courses/30/lessons/59043?language=mysql) | 3 | `ANIMAL_INS`, `ANIMAL_OUTS` | ☐ |
| [오랜 기간 보호한 동물(1)](https://school.programmers.co.kr/learn/courses/30/lessons/59044?language=mysql) | 3 | `ANIMAL_INS`, `ANIMAL_OUTS` | ☐ |
| [보호소에서 중성화한 동물](https://school.programmers.co.kr/learn/courses/30/lessons/59045?language=mysql) | 4 | `ANIMAL_INS`, `ANIMAL_OUTS` | ☐ |
| [5월 식품들의 총매출 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/131117?language=mysql) | 4 | `FOOD_PRODUCT`, `FOOD_ORDER` | ☐ |
| [그룹별 조건에 맞는 식당 목록 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/131124?language=mysql) | 4 | `MEMBER_PROFILE`, `REST_REVIEW` | ☐ |
| [주문량이 많은 아이스크림들 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/133027?language=mysql) | 4 | `FIRST_HALF`, `JULY` | ☐ |
| [특정 기간동안 대여 가능한 자동차들의 대여비용 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/157339?language=mysql) | 4 | `CAR_RENTAL_COMPANY_CAR`, `CAR_RENTAL_COMPANY_RENTAL_HISTORY`, `CAR_RENTAL_COMPANY_DISCOUNT_PLAN` | ☐ |
| [FrontEnd 개발자 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/276035?language=mysql) | 4 | `SKILLCODES`, `DEVELOPERS` | ☐ |
| [상품을 구매한 회원 비율 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/131534?language=mysql) | 5 | `USER_INFO`, `ONLINE_SALE` | ☐ |

### String, Date (19문제)

| 문제 | Lv | 테이블 | 완료 |
|---|---|---|---|
| [자동차 대여 기록에서 장기/단기 대여 구분하기](https://school.programmers.co.kr/learn/courses/30/lessons/151138?language=mysql) | 1 | `CAR_RENTAL_COMPANY_RENTAL_HISTORY` | ☐ |
| [특정 옵션이 포함된 자동차 리스트 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/157343?language=mysql) | 1 | `CAR_RENTAL_COMPANY_CAR` | ☐ |
| [한 해에 잡은 물고기 수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/298516?language=mysql) | 1 | `FISH_INFO` | ☐ |
| [루시와 엘라 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/59046?language=mysql) | 2 | `ANIMAL_INS` | ☐ |
| [이름에 el이 들어가는 동물 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/59047?language=mysql) | 2 | `ANIMAL_INS` | ☐ |
| [중성화 여부 파악하기](https://school.programmers.co.kr/learn/courses/30/lessons/59409?language=mysql) | 2 | `ANIMAL_INS` | ☐ |
| [DATETIME에서 DATE로 형 변환](https://school.programmers.co.kr/learn/courses/30/lessons/59414?language=mysql) | 2 | `ANIMAL_INS` | ☐ |
| [카테고리 별 상품 개수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/131529?language=mysql) | 2 | `PRODUCT` | ☐ |
| [자동차 평균 대여 기간 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/157342?language=mysql) | 2 | `CAR_RENTAL_COMPANY_RENTAL_HISTORY` | ☐ |
| [조건에 부합하는 중고거래 상태 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/164672?language=mysql) | 2 | `USED_GOODS_BOARD` | ☐ |
| [연도 별 평균 미세먼지 농도 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/284530?language=mysql) | 2 | `AIR_POLLUTION` | ☐ |
| [분기별 분화된 대장균의 개체 수 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/299308?language=mysql) | 2 | `ECOLI_DATA` | ☐ |
| [오랜 기간 보호한 동물(2)](https://school.programmers.co.kr/learn/courses/30/lessons/59411?language=mysql) | 3 | `ANIMAL_INS`, `ANIMAL_OUTS` | ☐ |
| [조건별로 분류하여 주문상태 출력하기](https://school.programmers.co.kr/learn/courses/30/lessons/131113?language=mysql) | 3 | `FOOD_ORDER` | ☐ |
| [대여 기록이 존재하는 자동차 리스트 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/157341?language=mysql) | 3 | `CAR_RENTAL_COMPANY_CAR`, `CAR_RENTAL_COMPANY_RENTAL_HISTORY` | ☐ |
| [조건에 맞는 사용자 정보 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/164670?language=mysql) | 3 | `USED_GOODS_USER`, `USED_GOODS_BOARD` | ☐ |
| [조회수가 가장 많은 중고거래 게시판의 첨부파일 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/164671?language=mysql) | 3 | `USED_GOODS_BOARD`, `USED_GOODS_FILE` | ☐ |
| [취소되지 않은 진료 예약 조회하기](https://school.programmers.co.kr/learn/courses/30/lessons/132204?language=mysql) | 4 | `PATIENT`, `DOCTOR`, `APPOINTMENT` | ☐ |
| [자동차 대여 기록 별 대여 금액 구하기](https://school.programmers.co.kr/learn/courses/30/lessons/151141?language=mysql) | 4 | `CAR_RENTAL_COMPANY_CAR`, `CAR_RENTAL_COMPANY_RENTAL_HISTORY`, `CAR_RENTAL_COMPANY_DISCOUNT_PLAN` | ☐ |

### 2021 Dev-Matching: 웹 백엔드 개발자(상반기) (1문제)

| 문제 | Lv | 테이블 | 완료 |
|---|---|---|---|
| [헤비 유저가 소유한 장소](https://school.programmers.co.kr/learn/courses/30/lessons/77487?language=mysql) | 3 | `PLACES` | ☐ |

### Summer/Winter Coding(2019) (1문제)

| 문제 | Lv | 테이블 | 완료 |
|---|---|---|---|
| [우유와 요거트가 담긴 장바구니](https://school.programmers.co.kr/learn/courses/30/lessons/62284?language=mysql) | 4 | `CART_PRODUCTS` | ☐ |
