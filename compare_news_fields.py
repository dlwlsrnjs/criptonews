import csv
from news_apis.coindesk import CoinDeskAPI
from news_apis.newsdataio import NewsDataIOAPI
from news_apis.cryptopanic import CryptoPanicAPI

COINDESK_KEY = "YOUR_COINDESK_KEY"
NEWSDATAIO_KEY = "pub_1a03be3d56924d15a900eb8ea376adf0"
CRYPTOPANIC_KEY = "6fa5942ac8e6e044d02fc8a8b168607a8fc818dd"

# 각 API별 원본 데이터 2개씩만 수집
coindesk = CoinDeskAPI(COINDESK_KEY)
coindesk_news = coindesk.fetch_news(limit=2)
newsdata = NewsDataIOAPI(NEWSDATAIO_KEY)
newsdata_news = newsdata.fetch_news(q="crypto")[:2]
cryptopanic = CryptoPanicAPI(CRYPTOPANIC_KEY)
cryptopanic_news = cryptopanic.fetch_news()[:2]

def write_fields_csv(filename, items):
    # 모든 키를 합쳐서 필드명 추출
    all_fields = set()
    for item in items:
        all_fields.update(item.keys())
    all_fields = sorted(all_fields)
    with open(filename, "w", newline='', encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=all_fields)
        writer.writeheader()
        for item in items:
            writer.writerow(item)

write_fields_csv("coindesk_fields.csv", coindesk_news)
write_fields_csv("newsdataio_fields.csv", newsdata_news)
write_fields_csv("cryptopanic_fields.csv", cryptopanic_news)

print("CSV 파일로 각 API의 원본 필드 구조를 저장했습니다.")
