# criptonews

> 다양한 크립토 뉴스 API(CoinDesk, NewsData.io, CryptoPanic)에서 데이터를 수집·정규화하고, 실제 응답 필드 구조를 비교·분석하는 예제 프로젝트입니다.

---

## 프로젝트 구조 및 주요 코드 설명

- **news_apis/**
	- `base.py`: 모든 뉴스 API 클래스가 상속하는 추상 베이스 클래스
	- `coindesk.py`: CoinDesk 뉴스 API 연동 (Bearer 인증, 언어/카테고리/limit 지원)
	- `newsdataio.py`: NewsData.io 뉴스 API 연동 (apikey 쿼리, q=crypto 등 키워드 필터)
	- `cryptopanic.py`: CryptoPanic 뉴스 API 연동 (auth_token 쿼리, public=true)
	- `normalize.py`: 각 API별 응답을 `{published_at, title, url, source, lang, coins, sentiment}` 표준 스키마로 변환
	- `__init__.py`: 패키지 초기화

- **test_fetch_news.py**
	- 3개 API에서 뉴스 데이터를 받아 표준화 파서로 변환해 출력하는 테스트 스크립트
	- 각 API 키는 상단 변수(COINDESK_KEY, NEWSDATAIO_KEY, CRYPTOPANIC_KEY)로 관리

- **compare_news_fields.py**
	- 각 API에서 받아온 원본 데이터의 모든 필드 구조를 csv로 저장 (coindesk_fields.csv 등)

- **coindesk_fields.csv, newsdataio_fields.csv, cryptopanic_fields.csv**
	- 실제 API 응답의 필드 구조 예시 (각 2건씩)

---

## API 키 설정

- CoinDesk: `COINDESK_KEY` (Bearer 인증)
- NewsData.io: `NEWSDATAIO_KEY` (apikey 쿼리)
- CryptoPanic: `CRYPTOPANIC_KEY` (auth_token 쿼리)

각 키는 test_fetch_news.py, compare_news_fields.py 상단에서 직접 입력/수정합니다.

---

## 실제 데이터 구조 비교 및 분석

### CoinDesk
- 주요 필드: `TITLE`, `BODY`, `PUBLISHED_ON`, `LANG`, `URL`, `CATEGORY_DATA`, `SOURCE_DATA` 등
- 기사 본문, 카테고리, 키워드, 이미지, 점수, 감성 등 다양한 메타 포함
- 예시:
	- TITLE: 기사 제목
	- BODY: 기사 요약/본문
	- PUBLISHED_ON: 게시 타임스탬프(UNIX)
	- CATEGORY_DATA: 코인/섹터 분류
	- URL: 원문 링크

### NewsData.io
- 주요 필드: `title`, `description`, `link`, `pubDate`, `category`, `language`, `source_id`, `keywords` 등
- 기사 요약, 카테고리, 언어, 키워드, 이미지, 작성자 등 포함
- 일부 AI/유료 플랜 전용 필드 존재(무료 플랜은 값이 없음)
- 예시:
	- title: 기사 제목
	- description: 요약
	- link: 원문 링크
	- pubDate: 게시일(YYYY-MM-DD HH:MM:SS)
	- category: 카테고리(리스트)

### CryptoPanic
- 주요 필드: `title`, `description`, `created_at`, `published_at`, `kind` 등
- 기사 제목, 요약, 게시/생성 시각, 종류(news/media 등)
- 예시:
	- title: 기사 제목
	- description: 요약
	- created_at: 생성 시각(ISO8601)
	- kind: 뉴스 종류

---

## 코드 동작 방식 요약

1. 각 API별 fetch_news()로 기사 데이터 수집
2. normalize.py의 표준화 함수로 `{published_at, title, url, source, lang, coins, sentiment}` 형태로 변환
3. compare_news_fields.py로 원본 필드 구조를 csv로 저장해 비교

---

## 평가 및 분석

- **CoinDesk**: 메타데이터가 가장 풍부(카테고리, 감성, 키워드, 이미지 등). 구조가 복잡하지만, 다양한 분석에 활용 가능.
- **NewsData.io**: 글로벌/다국어 지원이 강점. 무료 플랜은 일부 필드 제한, 기사 요약/카테고리/키워드 중심.
- **CryptoPanic**: 집계형 뉴스 + 커뮤니티 반응(투표 등) 활용 가능. 필드 구조는 단순하지만, 실시간성/커뮤니티 신호에 강점.

---

## 활용 예시

1. 크립토 뉴스 집계 및 비교 분석
2. 표준화된 스키마로 DB 저장/머신러닝/시각화 등 후처리
3. 각 API별 특성(메타, 언어, 커뮤니티 반응 등)에 맞춘 워크플로 설계

---

본 프로젝트는 크립토 뉴스 데이터 수집, 구조 비교, 표준화 파이프라인의 실전 예시입니다.
