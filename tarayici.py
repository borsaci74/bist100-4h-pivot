import os
import requests
import yfinance as yf
import pandas as pd

APPS_SCRIPT_URL = os.environ.get("APPS_SCRIPT_URL")

BIST100 = {
    "AEFES.IS": "Anadolu Efes", "AGHOL.IS": "Anadolu Grubu Holding", "AHGAZ.IS": "Ahlatcı Doğal Gaz",
    "AKBNK.IS": "Akbank", "AKCNS.IS": "Akçansa Çimento", "AKFYE.IS": "Akfen Yenilenebilir Enerji",
    "AKSA.IS": "Aksa Akrilik", "AKSEN.IS": "Aksa Enerji", "ALARK.IS": "Alarko Holding",
    "ALBRK.IS": "Albaraka Türk", "ALFAS.IS": "Alfa Solar Enerji", "ALTNY.IS": "Altınay Savunma",
    "ANHYT.IS": "Anadolu Hayat Emeklilik", "ANSGR.IS": "Anadolu Sigorta", "ARCLK.IS": "Arçelik",
    "ARDYZ.IS": "ARD Bilişim", "ASELS.IS": "Aselsan", "ASTOR.IS": "Astor Enerji",
    "BERA.IS": "Bera Holding", "BIMAS.IS": "BİM Mağazalar", "BRSAN.IS": "Borusan Boru",
    "BRYAT.IS": "Borusan Yatırım", "BSOKE.IS": "Batısöke Çimento", "BTCIM.IS": "Batıçim Çimento",
    "CANTE.IS": "Çan2 Termik", "CCOLA.IS": "Coca-Cola İçecek", "CIMSA.IS": "Çimsa Çimento",
    "CLEBI.IS": "Çelebi Hava Servisi", "CWENE.IS": "CW Enerji", "DOAS.IS": "Doğuş Otomotiv",
    "DOHOL.IS": "Doğan Holding", "ECILC.IS": "Eczacıbaşı İlaç", "ECZYT.IS": "Eczacıbaşı Yatırım",
    "EGEEN.IS": "Ege Endüstri", "EKGYO.IS": "Emlak Konut GYO", "ENERY.IS": "Enerya Enerji",
    "ENJSA.IS": "Enerjisa Enerji", "ENKAI.IS": "Enka İnşaat", "EREGL.IS": "Erdemir",
    "EUPWR.IS": "Europower Enerji", "FENER.IS": "Fenerbahçe Futbol", "FROTO.IS": "Ford Otosan",
    "GARAN.IS": "Garanti BBVA", "GESAN.IS": "Girişim Elektrik", "GOLTS.IS": "Göltaş Çimento",
    "GUBRF.IS": "Gübre Fabrikaları", "HALKB.IS": "Halkbank", "HEKTS.IS": "Hektaş",
    "ISCTR.IS": "İş Bankası (C)", "ISDMR.IS": "İskenderun Demir Çelik", "ISGYO.IS": "İş GYO",
    "ISMEN.IS": "İş Yatırım Menkul Değerler", "IZENR.IS": "İzdemir Enerji", "KARSN.IS": "Karsan Otomotiv",
    "KAYSE.IS": "Kayseri Şeker", "KCAER.IS": "Kocaer Çelik", "KCHOL.IS": "Koç Holding",
    "KLSER.IS": "Kaleseramik", "KONTR.IS": "Kontrolmatik Teknoloji", "KONYA.IS": "Konya Çimento",
    "KOZAA.IS": "Koza Anadolu Metal", "KOZAL.IS": "Koza Altın", "KRDMD.IS": "Kardemir (D)",
    "KTLEV.IS": "Katılımevim", "LMKDC.IS": "Limak Doğu Anadolu Çimento", "MAVI.IS": "Mavi Giyim",
    "MGROS.IS": "Migros Ticaret", "MIATK.IS": "Mia Teknoloji", "MPARK.IS": "MLP Sağlık",
    "OBAMS.IS": "Oba Makarnacılık", "ODAS.IS": "Odaş Elektrik", "OTKAR.IS": "Otokar",
    "OYAKC.IS": "Oyak Çimento", "PASEU.IS": "Pasifik Eurasia", "PEKGY.IS": "Peker GYO",
    "PETKM.IS": "Petkim", "PGSUS.IS": "Pegasus Hava Taşımacılığı", "QUAGR.IS": "Qua Granite",
    "REEDR.IS": "Reeder Teknoloji", "RYGYO.IS": "Reysaş GYO", "RYSAS.IS": "Reysaş Lojistik",
    "SAHOL.IS": "Sabancı Holding", "SASA.IS": "Sasa Polyester", "SDTTR.IS": "SDT Uzay ve Savunma",
    "SELEC.IS": "Selçuk Ecza Deposu", "SISE.IS": "Şişecam", "SKBNK.IS": "Şekerbank",
    "SMRTG.IS": "Smart Güneş Enerjisi", "SOKM.IS": "Şok Marketler", "TABGD.IS": "Tab Gıda",
    "TAVHL.IS": "TAV Havalimanları", "TCELL.IS": "Turkcell", "THYAO.IS": "Türk Hava Yolları",
    "TKFEN.IS": "Tekfen Holding", "TOASO.IS": "Tofaş Oto. Fab.", "TSKB.IS": "T.S.K.B.",
    "TTKOM.IS": "Türk Telekom", "TTRAK.IS": "Türk Traktör", "TUKAS.IS": "Tukaş Gıda",
    "TUPRS.IS": "Tüpraş", "TURSG.IS": "Türkiye Sigorta", "ULKER.IS": "Ülker Bisküvi",
    "VAKBN.IS": "VakıfBank", "VESBE.IS": "Vestel Beyaz Eşya", "VESTL.IS": "Vestel Elektronik",
    "YEOTK.IS": "Yeo Teknoloji", "YKBNK.IS": "Yapı Kredi Bankası", "YYLGD.IS": "Yayla Agro Gıda",
    "ZOREN.IS": "Zorlu Enerji"
}

def main():
    semboller = list(BIST100.keys())
    print("BIST 100 1 saatlik veriler indiriliyor...")
    df_1h = yf.download(semboller, period="10d", interval="1h", group_by="ticker", progress=False, threads=True)
    df_1d = yf.download(semboller, period="5d", interval="1d", group_by="ticker", progress=False, threads=True)

    sonuclar = []
    for sembol in semboller:
        try:
            sub = df_1h[sembol].dropna()
            if len(sub) < 8:
                continue

            # 1 saatlik mumları 4 saatlik (4h) mumlara dönüştürme
            df_4h = sub.resample("4h").agg({
                "Open": "first",
                "High": "max",
                "Low": "min",
                "Close": "last"
            }).dropna()

            if len(df_4h) < 2:
                continue

            guncel_fiyat = float(df_4h["Close"].iloc[-1])
            onceki_4h = df_4h.iloc[-2]
            yuksek = float(onceki_4h["High"])
            dusuk = float(onceki_4h["Low"])
            kapanis = float(onceki_4h["Close"])

            # Günlük değişim hesabı
            gunluk_sub = df_1d[sembol].dropna()
            if len(gunluk_sub) >= 2:
                onceki_gun_kapanis = float(gunluk_sub["Close"].iloc[-2])
                degisim = ((guncel_fiyat - onceki_gun_kapanis) / onceki_gun_kapanis) * 100
            else:
                degisim = 0.0

            # Fibonacci Pivot (4H)
            pivot = (yuksek + dusuk + kapanis) / 3
            aralik = yuksek - dusuk

            r1 = pivot + (0.382 * aralik)
            r2 = pivot + (0.618 * aralik)
            r3 = pivot + (1.000 * aralik)

            s1 = pivot - (0.382 * aralik)
            s2 = pivot - (0.618 * aralik)
            s3 = pivot - (1.000 * aralik)

            durum, detay = "YATAY", "Pivot Aralığında"
            if guncel_fiyat > r3: durum, detay = "DIRENC_KIRILIMI", "4H R3 Üzeri Güçlü Kırılım"
            elif guncel_fiyat > r2: durum, detay = "DIRENC_KIRILIMI", "4H R2 Direnci Kırıldı"
            elif guncel_fiyat > r1: durum, detay = "DIRENC_KIRILIMI", "4H R1 Direnci Kırıldı"
            elif guncel_fiyat < s3: durum, detay = "DESTEK_KIRILIMI", "4H S3 Altı Sert Kırılım"
            elif guncel_fiyat < s2: durum, detay = "DESTEK_KIRILIMI", "4H S2 Desteği Kırıldı"
            elif guncel_fiyat < s1: durum, detay = "DESTEK_KIRILIMI", "4H S1 Desteği Kırıldı"
            elif guncel_fiyat > pivot: durum, detay = "PIVOT_USTU", "4H Pivot Üzerinde Pozitif"
            elif guncel_fiyat < pivot: durum, detay = "PIVOT_ALTI", "4H Pivot Altında Negatif"

            sonuclar.append({
                "k": sembol.replace(".IS", ""),
                "ad": BIST100[sembol],
                "f": round(guncel_fiyat, 2),
                "deg": round(degisim, 2),
                "s3": round(s3, 2), "s2": round(s2, 2), "s1": round(s1, 2),
                "p": round(pivot, 2),
                "r1": round(r1, 2), "r2": round(r2, 2), "r3": round(r3, 2),
                "durum": durum,
                "detay": detay
            })
        except Exception:
            continue

    print(f"Başarıyla hesaplanan 4H hisse sayısı: {len(sonuclar)}")
    if sonuclar and APPS_SCRIPT_URL:
        gonder = requests.post(APPS_SCRIPT_URL, json={"veriler": sonuclar}, timeout=30)
        print("Apps Script Yanıtı:", gonder.text)

if __name__ == "__main__":
    main()
