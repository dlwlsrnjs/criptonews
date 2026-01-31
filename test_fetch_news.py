from news_apis.coindesk import CoinDeskAPI
from news_apis.newsdataio import NewsDataIOAPI
from news_apis.cryptopanic import CryptoPanicAPI
from news_apis.normalize import (
    normalize_coindesk, normalize_newsdataio, normalize_cryptopanic
)

# 여기에 본인의 API 키를 입력하세요

COINDESK_KEY = "YOUR_COINDESK_KEY"
NEWSDATAIO_KEY = "pub_1a03be3d56924d15a900eb8ea376adf0"
CRYPTOPANIC_KEY = "6fa5942ac8e6e044d02fc8a8b168607a8fc818dd"


def main():
    # CoinDesk
    try:
        coindesk = CoinDeskAPI(COINDESK_KEY)
        coindesk_news = coindesk.fetch_news(limit=2)
        print("[CoinDesk]", [normalize_coindesk(n) for n in coindesk_news])
    except Exception as e:
        print("[CoinDesk] Error:", e)

    # NewsData.io
    try:
        newsdata = NewsDataIOAPI(NEWSDATAIO_KEY)
        newsdata_news = newsdata.fetch_news(q="crypto")
        print("[NewsData.io]", [normalize_newsdataio(n) for n in newsdata_news[:2]])
    except Exception as e:
        print("[NewsData.io] Error:", e)

    # CryptoPanic
    try:
        cryptopanic = CryptoPanicAPI(CRYPTOPANIC_KEY)
        cryptopanic_news = cryptopanic.fetch_news()
        print("[CryptoPanic]", [normalize_cryptopanic(n) for n in cryptopanic_news[:2]])
    except Exception as e:
        print("[CryptoPanic] Error:", e)

if __name__ == "__main__":
    main()
