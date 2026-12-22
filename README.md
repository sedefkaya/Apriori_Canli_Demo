# Apriori Canlı Demo 

"Birliktelik Kuralları ve Apriori Algoritması" sunum konusunun Canlı Python Demo örneği için hazırlanan mini  uygulama.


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
├── Demoyu_Ac.command          # tıklayınca notebook'u açar 
└── requirements.txt
```

## Kurulum

Python 3.10+ gerekir. Repoyu indirdikten sonra sanal ortamı kurun:

```bash
cd Apriori_Canli_Demo   # repoyu klonladığınız klasör
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```
