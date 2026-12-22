"""
Canlı Python Demosu — Birliktelik Kuralları ve Apriori (Sunum Bölüm 4, slayt 33)

Veri: Groceries veri seti (gerçek süpermarket kasa kayıtları, 9835 alışveriş, 169 ürün).
Ayrıntılar için veri_yukle.py.

Slayttaki 4 adımı sırayla uygular:
  1) Veri seti hazırlığı   : yükleme, özet istatistik, 0/1 matris
  2) Apriori çalıştırma    : sık öğe kümeleri + kurallar
  3) Eşik değer testi      : farklı min_sup / min_conf -> kural sayısı
  4) Sonuç yorumlama       : Lift > 1 ve yüksek confidence kurallar -> iş önerisi

Çalıştırma:
  python apriori_demo.py                 # tüm adımlar art arda
  python apriori_demo.py --canli         # her adımdan sonra Enter bekler (sunum için)
  python apriori_demo.py --ornek         # sunumdaki 5 işlemlik tabloyla çalışır
  python apriori_demo.py --ingilizce     # ürün adlarını orijinal (İngilizce) haliyle göster
  python apriori_demo.py --min-sup 0.02 --min-conf 0.3
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import TwoSlopeNorm
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

from veri_yukle import groceries_yukle, ornek_yukle

KLASOR = Path(__file__).parent
CIKTI = KLASOR / "cikti"

pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)
pd.set_option("display.max_colwidth", 60)


def baslik(metin: str) -> None:
    print("\n" + "=" * 70)
    print(f" {metin}")
    print("=" * 70)


def kume_yaz(s) -> str:
    return ", ".join(sorted(s))


# ---------------------------------------------------------------------------
# 1) VERİ SETİ HAZIRLIĞI
# ---------------------------------------------------------------------------
def adim1_veri_hazirligi(sepetler: list[list[str]], kaynak: str) -> pd.DataFrame:
    baslik("ADIM 1 — Veri Seti Hazırlığı")

    print(f"Veri seti: {kaynak}")
    print("İlk 5 alışveriş:")
    for i, sepet in enumerate(sepetler[:5], 1):
        print(f"  T{i}: {', '.join(sepet)}")

    boyutlar = pd.Series([len(s) for s in sepetler])
    print("\nÖzet istatistik")
    print(f"  İşlem (sepet) sayısı     : {len(sepetler)}")
    print(f"  Farklı ürün sayısı       : {len({u for s in sepetler for u in s})}")
    print(f"  Ortalama sepet büyüklüğü : {boyutlar.mean():.2f} ürün")
    print(f"  En küçük / en büyük      : {boyutlar.min()} / {boyutlar.max()} ürün")

    # 0/1 matris: satır = işlem, sütun = ürün
    te = TransactionEncoder()
    matris = pd.DataFrame(te.fit(sepetler).transform(sepetler), columns=te.columns_)
    matris.index = [f"T{i}" for i in range(1, len(matris) + 1)]

    tekil = matris.mean().sort_values(ascending=False)
    goster = list(tekil.index[:8])
    print(f"\nİkili (0/1) matris: {matris.shape[0]} satır x {matris.shape[1]} sütun")
    print("İlk 5 satır (yalnızca en çok satan 8 ürünün sütunları):")
    print(matris[goster].head().astype(int).to_string())

    print("\nEn çok satan 15 ürünün tekil desteği (Support):")
    for urun, deger in tekil.head(15).items():
        print(f"  {urun:<22} {deger:.3f}  {'█' * int(deger * 80)}")

    fig, ax = plt.subplots(figsize=(9, 4.8))
    tekil.head(20).plot.bar(ax=ax, color="#3f7d5c")
    ax.set_title("En çok satan 20 ürünün tekil destek değerleri")
    ax.set_ylabel("Support")
    ax.tick_params(axis="x", rotation=60)
    plt.setp(ax.get_xticklabels(), ha="right")
    fig.tight_layout()
    fig.savefig(CIKTI / "1_tekil_destek.png", dpi=150)
    plt.close(fig)
    print(f"\nGrafik kaydedildi: cikti/1_tekil_destek.png")
    return matris


# ---------------------------------------------------------------------------
# 2) APRIORI ÇALIŞTIRMA
# ---------------------------------------------------------------------------
def kurallari_uret(matris, min_sup, min_conf):
    sik = apriori(matris, min_support=min_sup, use_colnames=True)
    if sik.empty:
        return sik, pd.DataFrame()
    kurallar = association_rules(sik, metric="confidence", min_threshold=min_conf)
    return sik, kurallar


def adim2_apriori(matris, min_sup, min_conf):
    baslik(f"ADIM 2 — Apriori Çalıştırma  (min_sup = {min_sup}, min_conf = {min_conf})")

    sik, kurallar = kurallari_uret(matris, min_sup, min_conf)
    sik["boyut"] = sik["itemsets"].apply(len)

    print("Seviyelere göre sık öğe kümesi sayısı:")
    for k, adet in sik["boyut"].value_counts().sort_index().items():
        print(f"  L{k}: {adet} küme")

    print("\nEn yüksek destekli çoklu (2+) öğe kümeleri:")
    coklu = sik[sik["boyut"] >= 2].sort_values("support", ascending=False).head(10)
    for _, r in coklu.iterrows():
        print(f"  {{{kume_yaz(r['itemsets'])}}}".ljust(52) + f"support = {r['support']:.3f}")

    print(f"\nÜretilen kural sayısı: {len(kurallar)}")
    if not kurallar.empty:
        goster = tablo(kurallar.sort_values("lift", ascending=False).head(10))
        print(goster.to_string(index=False))
    return sik, kurallar


def tablo(kurallar: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame({
        "Kural (X ⇒ Y)": kurallar["antecedents"].apply(kume_yaz) + "  ⇒  "
                         + kurallar["consequents"].apply(kume_yaz),
        "support": kurallar["support"].round(3),
        "confidence": kurallar["confidence"].round(3),
        "lift": kurallar["lift"].round(2),
    })


# ---------------------------------------------------------------------------
# 3) EŞİK DEĞER TESTİ
# ---------------------------------------------------------------------------
def adim3_esik_testi(matris, sup_degerleri, conf_degerleri):
    baslik("ADIM 3 — Eşik Değer Testi")
    print("Her hücre: o min_sup / min_conf ikilisinde üretilen kural sayısı\n")

    sonuc = pd.DataFrame(index=[f"sup {s}" for s in sup_degerleri],
                         columns=[f"conf {c}" for c in conf_degerleri], dtype="int64")
    sik_sayilari = {}
    for s in sup_degerleri:
        sik = apriori(matris, min_support=s, use_colnames=True)
        sik_sayilari[s] = len(sik)
        for c in conf_degerleri:
            if sik.empty or (sik["itemsets"].apply(len) < 2).all():
                adet = 0
            else:
                adet = len(association_rules(sik, metric="confidence", min_threshold=c))
            sonuc.loc[f"sup {s}", f"conf {c}"] = int(adet)

    sonuc = sonuc.astype(int)
    print(sonuc.to_string())
    print("\nmin_sup'a göre sık öğe kümesi sayısı:")
    for s, adet in sik_sayilari.items():
        print(f"  min_sup = {s:<5} -> {adet} sık küme")
    print("\nGözlem: eşik düştükçe kural sayısı hızla artar (gürültü), "
          "yükseldikçe yalnızca en bariz kurallar kalır.")

    fig, ax = plt.subplots(figsize=(7, 4.5))
    im = ax.imshow(sonuc.values.astype(float), cmap="YlGn")
    ax.set_xticks(range(len(conf_degerleri)), [str(c) for c in conf_degerleri])
    ax.set_yticks(range(len(sup_degerleri)), [str(s) for s in sup_degerleri])
    ax.set_xlabel("min_conf")
    ax.set_ylabel("min_sup")
    ax.set_title("Eşik değerlerine göre kural sayısı")
    esik = sonuc.values.max() / 2
    for i in range(len(sup_degerleri)):
        for j in range(len(conf_degerleri)):
            v = int(sonuc.values[i, j])
            ax.text(j, i, v, ha="center", va="center", color="white" if v > esik else "black")
    fig.colorbar(im, ax=ax)
    fig.tight_layout()
    fig.savefig(CIKTI / "3_esik_testi.png", dpi=150)
    plt.close(fig)
    print("Grafik kaydedildi: cikti/3_esik_testi.png")
    return sonuc


# ---------------------------------------------------------------------------
# 4) SONUÇ YORUMLAMA
# ---------------------------------------------------------------------------
def adim4_yorumlama(kurallar, min_lift=1.0):
    baslik("ADIM 4 — Sonuç Yorumlama")
    if kurallar.empty:
        print("Bu eşiklerde kural çıkmadı; min_sup veya min_conf düşürülebilir.")
        return kurallar

    guclu = kurallar[kurallar["lift"] > min_lift].sort_values(
        ["lift", "confidence"], ascending=False)
    zayif = kurallar[kurallar["lift"] <= min_lift]

    print(f"Toplam {len(kurallar)} kuralın {len(guclu)} tanesi Lift > {min_lift} (pozitif ilişki), "
          f"{len(zayif)} tanesi Lift ≤ {min_lift}.")

    if not zayif.empty:
        print("\nConfidence eşiğini geçtiği halde anlamsız olanlar (Lift ≤ 1) — slayt 18'deki 'Ekmek ⇒ Süt' durumu:")
        print(tablo(zayif.sort_values("confidence", ascending=False).head(5)).to_string(index=False))
        print("  (Sonuçtaki ürün zaten çok sık satıldığı için confidence yüksek görünüyor; lift bunu düzeltiyor.)")

    print("\nSeçilen anlamlı kurallar ve iş önerileri (tek ürün ⇒ tek ürün):")
    tekli = guclu[(guclu["antecedents"].apply(len) == 1) & (guclu["consequents"].apply(len) == 1)]
    goruldu = set()
    for _, r in tekli.iterrows():
        # X⇒Y ve Y⇒X aynı ikiliyi anlatıyorsa bir kez yaz
        anahtar = frozenset(r["antecedents"] | r["consequents"])
        if anahtar in goruldu:
            continue
        goruldu.add(anahtar)
        x, y = kume_yaz(r["antecedents"]), kume_yaz(r["consequents"])
        print(f"\n  • {x} ⇒ {y}")
        print(f"    support={r['support']:.3f}  confidence={r['confidence']:.2f}  lift={r['lift']:.2f}")
        print(f"    {x} içeren sepetlerde {y} görülme oranı: %{r['confidence'] * 100:.0f} "
              f"(tesadüfe göre {r['lift']:.2f} kat daha sık).")
        print(f"    Öneri: [{x}] ve [{y}] yan yana raflansın veya birlikte kampanyaya alınsın.")
        if len(goruldu) == 6:
            break

    fig, ax = plt.subplots(figsize=(8, 5))
    nokta = ax.scatter(kurallar["support"], kurallar["confidence"], c=kurallar["lift"],
                       cmap="RdYlGn", s=60, edgecolors="grey",
                       norm=TwoSlopeNorm(vmin=0, vcenter=1, vmax=max(2, kurallar["lift"].max())))
    ax.set_xlabel("Support")
    ax.set_ylabel("Confidence")
    ax.set_title("Kurallar: Support - Confidence (renk = Lift)")
    fig.colorbar(nokta, ax=ax, label="Lift")
    fig.tight_layout()
    fig.savefig(CIKTI / "4_kurallar.png", dpi=150)
    plt.close(fig)

    tablo(guclu).to_csv(CIKTI / "anlamli_kurallar.csv", index=False, encoding="utf-8-sig")
    print("\nGrafik kaydedildi : cikti/4_kurallar.png")
    print("Kural listesi     : cikti/anlamli_kurallar.csv")
    return guclu


def main():
    p = argparse.ArgumentParser(description="Apriori canlı demo")
    p.add_argument("--ornek", action="store_true", help="sunumdaki 5 işlemlik tabloyu kullan")
    p.add_argument("--ingilizce", action="store_true", help="Groceries ürün adlarını çevirmeden göster")
    p.add_argument("--min-sup", type=float, default=None)
    p.add_argument("--min-conf", type=float, default=None)
    p.add_argument("--canli", action="store_true", help="adımlar arasında Enter bekle")
    args = p.parse_args()

    CIKTI.mkdir(exist_ok=True)
    if args.ornek:
        sepetler = [urunler for _, urunler in ornek_yukle()]
        kaynak = "Sunumdaki 5 işlemlik örnek tablo (slayt 10)"
        min_sup, min_conf = args.min_sup or 0.6, args.min_conf or 0.7
        sup_list, conf_list = [0.2, 0.4, 0.6, 0.8], [0.5, 0.7, 0.9]
    else:
        sepetler = groceries_yukle(turkce=not args.ingilizce)
        kaynak = "Groceries (Hahsler vd., R arules paketi) — 30 günlük gerçek süpermarket kayıtları"
        min_sup, min_conf = args.min_sup or 0.01, args.min_conf or 0.2
        sup_list, conf_list = [0.005, 0.01, 0.02, 0.03, 0.05], [0.1, 0.2, 0.3, 0.4, 0.5]

    def bekle():
        if args.canli:
            try:
                input("\n[Devam etmek için Enter] ")
            except EOFError:
                pass

    matris = adim1_veri_hazirligi(sepetler, kaynak)
    bekle()
    _, kurallar = adim2_apriori(matris, min_sup, min_conf)
    bekle()
    adim3_esik_testi(matris, sup_list, conf_list)
    bekle()
    adim4_yorumlama(kurallar)


if __name__ == "__main__":
    main()
