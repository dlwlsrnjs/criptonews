# criptonews

크립토 뉴스 API 연동 예제 (CoinDesk, NewsData.io, CryptoPanic)

## 주요 파일

- news_apis/ : API별 연동 모듈 및 표준화 파서
- test_fetch_news.py : 3개 API에서 뉴스 수집 및 표준화 테스트
- compare_news_fields.py : 각 API 원본 데이터 필드 구조를 csv로 저장
- *_fields.csv : 각 API별 원본 데이터 필드 구조 예시

## 사용법

1. API 키를 test_fetch_news.py, compare_news_fields.py에 입력
2. python test_fetch_news.py (뉴스 표준화 테스트)
3. python compare_news_fields.py (필드 구조 csv 저장)

## 주요 API
- CoinDesk
- NewsData.io
- CryptoPanic

---

본 프로젝트는 크립토 뉴스 데이터 수집 및 비교를 위한 예제입니다.
