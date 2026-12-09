import os
import requests

APPS_SCRIPT_URL = os.environ.get("APPS_SCRIPT_URL")

BIST100 = {
    "BIST:AEFES": "Anadolu Efes", "BIST:AGHOL": "Anadolu Grubu Holding", "BIST:AHGAZ": "Ahlatcı Doğal Gaz",
    "BIST:AKBNK": "Akbank", "BIST:AKCNS": "Akçansa Çimento", "BIST:AKFYE": "Akfen Yenilenebilir Enerji",
    "BIST:AKSA": "Aksa Akrilik", "BIST:AKSEN": "Aksa Enerji", "BIST:ALARK": "Alarko Holding",
    "BIST:ALBRK": "Albaraka Türk", "BIST:ALFAS": "Alfa Solar Enerji", "BIST:ALTNY": "Altınay Savunma",
    "BIST:ANHYT": "Anadolu Hayat Emeklilik", "BIST:ANSGR": "Anadolu Sigorta", "BIST:ARCLK": "Arçelik",
    "BIST:ARDYZ": "ARD Bilişim", "BIST:ASELS": "Aselsan", "BIST:ASTOR": "Astor Enerji",
    "BIST:BERA": "Bera Holding", "BIST:BIMAS": "BİM Mağazalar", "BIST:BRSAN": "Borusan Boru",
    "BIST:BRYAT": "Borusan Yatırım", "BIST:BSOKE": "Batısöke Çimento", "BIST:BTCIM": "Batıçim Çimento",
    "BIST:CANTE": "Çan2 Termik", "BIST:CCOLA": "Coca-Cola İçecek", "BIST:CIMSA": "Çimsa Çimento",
    "BIST:CLEBI": "Çelebi Hava Servisi", "BIST:CWENE": "CW Enerji", "BIST:DOAS": "Doğuş Otomotiv",
    "BIST:DOHOL": "Doğan Holding", "BIST:ECILC": "Eczacıbaşı İlaç", "BIST:ECZYT": "Eczacıbaşı Yatırım",
    "BIST:EGEEN": "Ege Endüstri", "BIST:EKGYO": "Emlak Konut GYO", "BIST:ENERY": "Enerya Enerji",
    "BIST:ENJSA": "Enerjisa Enerji", "BIST:ENKAI": "Enka İnşaat", "BIST:EREGL": "Erdemir",
    "BIST:EUPWR": "Europower Enerji", "BIST:FENER": "Fenerbahçe Futbol", "BIST:FROTO": "Ford Otosan",
    "BIST:GARAN": "Garanti BBVA", "BIST:GESAN": "Girişim Elektrik", "BIST:GOLTS": "Göltaş Çimento",
    "BIST:GUBRF": "Gübre Fabrikaları", "BIST:HALKB": "Halkbank", "BIST:HEKTS": "Hektaş",
    "BIST:ISCTR": "İş Bankası (C)", "BIST:ISDMR": "İskenderun Demir Çelik", "BIST:ISGYO": "İş GYO",
    "BIST:ISMEN": "İş Yatırım Menkul Değerler", "BIST:IZENR": "İzdemir Enerji", "BIST:KARSN": "Karsan Otomotiv",
    "BIST:KAYSE": "Kayseri Şeker", "BIST:KCAER": "Kocaer Çelik", "BIST:KCHOL": "Koç Holding",
    "BIST:KLSER": "Kaleseramik", "BIST:KONTR": "Kontrolmatik Teknoloji", "BIST:KONYA": "Konya Çimento",
    "BIST:KOZAA": "Koza Anadolu Metal", "BIST:KOZAL": "Koza Altın", "BIST:KRDMD": "Kardemir (D)",
    "BIST:KTLEV": "Katılımevim", "BIST:LMKDC": "Limak Doğu Anadolu Çimento", "BIST:MAVI": "Mavi Giyim",
    "BIST:MGROS": "Migros Ticaret", "BIST:MIATK": "Mia Teknoloji", "BIST:MPARK": "MLP Sağlık",
    "BIST:OBAMS": "Oba Makarnacılık", "BIST:ODAS": "Odaş Elektrik", "BIST:OTKAR": "Otokar",
    "BIST:OYAKC": "Oyak Çimento", "BIST:PASEU": "Pasifik Eurasia", "BIST:PEKGY": "Peker GYO",
    "BIST:PETKM": "Petkim", "BIST:PGSUS": "Pegasus Hava Taşımacılığı", "BIST:QUAGR": "Qua Granite",
    "BIST:REEDR": "Reeder Teknoloji", "BIST:RYGYO": "Reysaş GYO", "BIST:RYSAS": "Reysaş Lojistik",
    "BIST:SAHOL": "Sabancı Holding", "BIST:SASA": "Sasa Polyester", "BIST:SDTTR": "SDT Uzay ve Savunma",
    "BIST:SELEC": "Selçuk Ecza Deposu", "BIST:SISE": "Şişecam", "BIST:SKBNK": "Şekerbank",
    "BIST:SMRTG": "Smart Güneş Enerjisi", "BIST:SOKM": "Şok Marketler", "BIST:TABGD": "Tab Gıda",
    "BIST:TAVHL": "TAV Havalimanları", "BIST:TCELL": "Turkcell", "BIST:THYAO": "Türk Hava Yolları",
    "BIST:TKFEN": "Tekfen Holding", "BIST:TOASO": "Tofaş Oto. Fab.", "BIST:TSKB": "T.S.K.B.",
    "BIST:TTKOM": "Türk Telekom", "BIST:TTRAK": "Türk Traktör", "BIST:TUKAS": "Tukaş Gıda",
    "BIST:TUPRS": "Tüpraş", "BIST:TURSG": "Türkiye Sigorta", "BIST:ULKER": "Ülker Bisküvi",
    "BIST:VAKBN": "VakıfBank", "BIST:VESBE": "Vestel Beyaz Eşya", "BIST:VESTL": "Vestel Elektronik",
    "BIST:YEOTK": "Yeo Teknoloji", "BIST:YKBNK": "Yapı Kredi Bankası", "BIST:YYLGD": "Yayla Agro Gıda",
    "BIST:ZOREN": "Zorlu Enerji"
}

def main():
    url = "https://tradingview.com"
    payload = {
        "symbols": {"tickers": list(BIST100.keys()), "query": {"types": []}},
        "columns": [
            "close", "change",
            "Pivot.M.Fibonacci.S3|240", "Pivot.M.Fibonacci.S2|240", "Pivot.M.Fibonacci.S1|240",
            "Pivot.M.Fibonacci.Middle|240",
            "Pivot.M.Fibonacci.R1|240", "Pivot.M.Fibonacci.R2|240", "Pivot.M.Fibonacci.R3|240"
        ]
    }
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Origin": "https://tradingview.com",
        "Referer": "https://tradingview.com"
    }
    res = requests.post(url, json=payload, headers=headers, timeout=20)
    res.raise_for_status()
    data = res.json().get("data", [])

    sonuclar = []
    for row in data:
        tam_kod = row["s"]
        d = row["d"]
        f, deg, s3, s2, s1, p, r1, r2, r3 = d
        if f is None or p is None:
            continue

        durum, detay = "YATAY", "Pivot Aralığında"
        if f > r3: durum, detay = "DIRENC_KIRILIMI", "4H R3 Üzeri Güçlü Kırılım"
        elif f > r2: durum, detay = "DIRENC_KIRILIMI", "4H R2 Direnci Kırıldı"
        elif f > r1: durum, detay = "DIRENC_KIRILIMI", "4H R1 Direnci Kırıldı"
        elif f < s3: durum, detay = "DESTEK_KIRILIMI", "4H S3 Altı Sert Kırılım"
        elif f < s2: durum, detay = "DESTEK_KIRILIMI", "4H S2 Desteği Kırıldı"
        elif f < s1: durum, detay = "DESTEK_KIRILIMI", "4H S1 Desteği Kırıldı"
        elif f > p: durum, detay = "PIVOT_USTU", "4H Pivot Üzerinde Pozitif"
        elif f < p: durum, detay = "PIVOT_ALTI", "4H Pivot Altında Negatif"

        sonuclar.append({
            "k": tam_kod.replace("BIST:", ""),
            "ad": BIST100.get(tam_kod, tam_kod),
            "f": round(f, 2), "deg": round(deg or 0, 2),
            "s3": round(s3, 2), "s2": round(s2, 2), "s1": round(s1, 2),
            "p": round(p, 2), "r1": round(r1, 2), "r2": round(r2, 2), "r3": round(r3, 2),
            "durum": durum, "detay": detay
        })

    print(f"Toplam {len(sonuclar)} hisse çekildi, Google E-Tablo'ya gönderiliyor...")
    gonder = requests.post(APPS_SCRIPT_URL, json={"veriler": sonuclar}, timeout=30)
    print("Apps Script Yanıtı:", gonder.text)

if __name__ == "__main__":
    main()
