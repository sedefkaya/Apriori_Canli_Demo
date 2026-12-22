# Apriori Canlı Demo — Sunum Bölüm 4

"Birliktelik Kuralları ve Apriori Algoritması" sunumunun 4. bölümü
(slayt 32–34: Canlı Python Demosu ve Genel Değerlendirme) için hazırlanan uygulama.

> Bilecik Şeyh Edebali Üniversitesi, Bilgisayar Mühendisliği – **Veri Madenciliği** dersi, 4 kişilik grup sunumunun 4. bölümü (Örnek Uygulama ve Test).

![Anlamlı birliktelik kuralları](cikti/4_kurallar.png)

## Veri seti

**Groceries** — gerçek bir süpermarketin 30 günlük kasa kayıtları.

- 9.835 alışveriş (sepet), 169 farklı ürün, sepet başına ortalama 4,4 ürün
- Kaynak: Hahsler, Hornik & Reutterer (2006), R `arules` paketi
- Kullanılan dosya: [stedy/Machine-Learning-with-R-datasets](https://github.com/stedy/Machine-Learning-with-R-datasets) → `groceries.csv`
- Kaggle ve GitHub'daki market sepeti / Apriori örneklerinde en sık kullanılan hazır veri setlerinden biri

Ürün adları veri setinde İngilizce. Sunumda Türkçe görünsün diye `veri_yukle.py`
içindeki `URUN_TR` sözlüğüyle çevrildi (ör. *whole milk* → Tam yağlı süt,
*rolls/buns* → Sandviç ekmeği, *root vegetables* → Kök sebzeler). Orijinal adları
görmek için `--ingilizce` seçeneği ya da notebook'ta `groceries_yukle(turkce=False)` kullanılabilir.

## Uygulama akışı (slayt 33)

| Adım | Ne yapılıyor |
|---|---|
| 1. Veri seti hazırlığı | Yükleme, özet istatistik, 9835 x 169'luk 0/1 matrise dönüştürme |
| 2. Apriori çalıştırma | `min_sup = 0.01` ile sık öğe kümeleri, `min_conf = 0.20` ile kurallar |
| 3. Eşik değer testi | Farklı `min_sup` / `min_conf` değerlerinde kural sayısı tablosu ve ısı haritası |
| 4. Sonuç yorumlama | Lift > 1 olan kuralların seçilmesi ve iş önerisine çevrilmesi |

## Dosyalar

```
Apriori_Canli_Demo/
├── Apriori_Canli_Demo.ipynb   # sunumda açılacak notebook (çıktıları içinde kayıtlı)
├── apriori_demo.py            # aynı 4 adım, terminalden çalışan sürüm
├── apriori_sifirdan.py        # kütüphanesiz Apriori: join + budama adım adım
├── veri_yukle.py              # veri setlerini yükler, ürün adlarını Türkçeye çevirir
├── veri/
│   ├── groceries.csv          # Groceries veri seti
│   └── ornek_5_islem.csv      # sunumdaki T1–T5 tablosu (slayt 10)
├── cikti/                     # grafikler ve kural listesi buraya kaydedilir
├── Demoyu_Ac.command          # çift tıklayınca notebook'u açar (macOS)
└── requirements.txt
```

## Kurulum

Python 3.10+ gerekir. Repoyu indirdikten sonra sanal ortamı kurun:

```bash
cd Apriori_Canli_Demo   # repoyu klonladığınız klasör
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Çalıştırma

**Notebook (sunum için önerilen):** `Demoyu_Ac.command` dosyasına çift tıklayın (macOS; sanal ortam yoksa kendisi kurar)
ya da terminalde:

```bash
.venv/bin/jupyter notebook Apriori_Canli_Demo.ipynb
```

Hücreler `Shift + Enter` ile tek tek çalıştırılır. Notebook çıktılarıyla birlikte
kayıtlı olduğu için bir sorun çıkarsa sonuçlar yine görünür.

**Terminal sürümü:**

```bash
.venv/bin/python apriori_demo.py --canli            # her adımdan sonra Enter bekler
.venv/bin/python apriori_demo.py --ingilizce        # ürün adları orijinal haliyle
.venv/bin/python apriori_demo.py --ornek            # sunumdaki 5 işlemlik tabloyla
.venv/bin/python apriori_demo.py --min-sup 0.02 --min-conf 0.3
.venv/bin/python apriori_sifirdan.py                # slayt 27–28'deki izlemeyi basar
```

## Sunumla bağlantı

- Notebook'taki ısınma bölümü slayt 18'deki iki kuralı kodla tekrar hesaplıyor:
  Bisküvi ⇒ Ekmek (lift 1.25) ve Ekmek ⇒ Süt (lift 0.94).
- `apriori_sifirdan.py` çıktısı slayt 17 (tekil destekler), 27 (Seviye 1–2) ve
  28 (C3 adaylarının budanması, L3 = ∅) ile birebir aynı.

## Öne çıkan sonuçlar

- **Adım 1:** En çok satan ürün tam yağlı süt; sepetlerin %25'inde var.
- **Adım 2:** min_sup = 0.01 ile 88 tekli, 213 ikili, 32 üçlü sık küme ve 234 kural çıkıyor.
- **Adım 3:** min_sup 0.01'den 0.005'e inince kural sayısı 234'ten 892'ye çıkıyor;
  0.05'e çıkınca neredeyse hiç kural kalmıyor (slayt 20).
- **Adım 4:** "Gazlı içecek ⇒ Tam yağlı süt" kuralı eşiği geçiyor (%23) ama lift 0.90.
  Süt zaten herkesin sepetinde olduğu için bu ilişki tesadüf; slayt 18'deki
  "Ekmek ⇒ Süt" örneğinin gerçek veride karşılığı.
- **Anlamlı kurallar:** Dana eti ⇒ Kök sebzeler (lift 3.04), Elma/armut ⇒ Tropikal meyve (2.57),
  Soğan ⇒ Diğer sebzeler (2.37), Lor ⇒ Yoğurt (2.33).
