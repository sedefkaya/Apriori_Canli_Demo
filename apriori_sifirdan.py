"""
Apriori'nin kütüphanesiz, sıfırdan yazılmış hali.

Sunumdaki 5 işlemlik örneği (slayt 10) adım adım izler ve ekrana
slayt 17, 18, 27 ve 28'deki tabloların aynısını basar:
  - tekil destekler
  - Seviye 1 ve Seviye 2 (C -> L)
  - Join ile C3 adayları ve budama
  - Bisküvi => Ekmek ve Ekmek => Süt kurallarının ölçütleri

Çalıştırma:  python apriori_sifirdan.py
             python apriori_sifirdan.py --min-sup 0.4
"""

import argparse
from itertools import combinations

from veri_yukle import ornek_yukle

ORNEK_5_ISLEM = ornek_yukle()

# Ürün sırası sunumdakiyle aynı olsun diye
SIRA = ["Ekmek", "Süt", "Bisküvi", "Yumurta"]


def kume_yaz(kume) -> str:
    return "{" + ", ".join(sorted(kume, key=SIRA.index)) + "}"


def destek_say(aday, islemler) -> int:
    return sum(1 for sepet in islemler if aday <= sepet)


def join(onceki_l, k):
    """L(k-1) içindeki kümeleri ikişer birleştirir.
    İki küme k-2 ortak öğe paylaşıyorsa birleşimleri k elemanlı bir aday olur."""
    adaylar = set()
    for a, b in combinations(onceki_l, 2):
        birlesim = a | b
        if len(birlesim) == k:
            adaylar.add(frozenset(birlesim))
    return sorted(adaylar, key=lambda s: [SIRA.index(x) for x in sorted(s, key=SIRA.index)])


def budama(aday, onceki_l):
    """Adayın (k-1) elemanlı tüm alt kümeleri L(k-1)'de var mı? Eksik olanları döndürür."""
    eksikler = []
    for alt in combinations(aday, len(aday) - 1):
        if frozenset(alt) not in onceki_l:
            eksikler.append(frozenset(alt))
    return eksikler


def apriori(islemler, min_sup):
    n = len(islemler)
    min_sayi = min_sup * n
    print(f"N = {n} işlem, min_sup = {min_sup:.2f} -> bir kümenin sık olması için "
          f"en az {min_sayi:g} sepette geçmesi gerekir.\n")

    # Seviye 1
    print("SEVİYE 1  (C1 -> L1)")
    c1 = [frozenset([u]) for u in SIRA]
    l_k = set()
    tum_sik = {}
    for aday in c1:
        sayi = destek_say(aday, islemler)
        sik = sayi >= min_sayi
        print(f"  {kume_yaz(aday):<28} {sayi}/{n} ({sayi / n:.2f})  {'✓' if sik else '✗ Elendi'}")
        if sik:
            l_k.add(aday)
            tum_sik[aday] = sayi
    print(f"  -> L1 = {len(l_k)} küme\n")

    k = 2
    while l_k:
        adaylar = join(l_k, k)
        if not adaylar:
            print(f"SEVİYE {k}: birleştirilecek aday kalmadı.\n")
            break

        print(f"SEVİYE {k}  (C{k} -> L{k})")
        yeni_l = set()
        for aday in adaylar:
            eksikler = budama(aday, l_k) if k > 2 else []
            if eksikler:
                eksik_yazi = ", ".join(kume_yaz(e) for e in eksikler)
                print(f"  {kume_yaz(aday):<28} BUDANDI  ({eksik_yazi} ∉ L{k - 1}, veri taranmadı)")
                continue
            sayi = destek_say(aday, islemler)
            sik = sayi >= min_sayi
            print(f"  {kume_yaz(aday):<28} {sayi}/{n} ({sayi / n:.2f})  {'✓' if sik else '✗ Elendi'}")
            if sik:
                yeni_l.add(aday)
                tum_sik[aday] = sayi
        print(f"  -> L{k} = {len(yeni_l)} küme\n")
        l_k = yeni_l
        k += 1

    print(f"Algoritma durdu: L{k - 1} = ∅\n")
    return tum_sik


def kural_olcutleri(x, y, islemler):
    n = len(islemler)
    sup_xy = destek_say(x | y, islemler) / n
    sup_x = destek_say(x, islemler) / n
    sup_y = destek_say(y, islemler) / n
    conf = sup_xy / sup_x
    lift = conf / sup_y
    return sup_xy, conf, lift


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-sup", type=float, default=0.60)
    args = parser.parse_args()

    islemler = [frozenset(urunler) for _, urunler in ORNEK_5_ISLEM]

    print("=" * 64)
    print(" Sıfırdan Apriori — sunumdaki 5 işlemlik örnek")
    print("=" * 64)
    for tid, urunler in ORNEK_5_ISLEM:
        print(f"  {tid}: {', '.join(urunler)}")
    print()

    apriori(islemler, args.min_sup)

    print("KURAL KARŞILAŞTIRMASI (slayt 18)")
    for x, y in [({"Bisküvi"}, {"Ekmek"}), ({"Ekmek"}, {"Süt"})]:
        sup, conf, lift = kural_olcutleri(frozenset(x), frozenset(y), islemler)
        yorum = "pozitif ilişki" if lift > 1 else ("bağımsız" if lift == 1 else "yüksek güvene rağmen zayıf")
        print(f"  {kume_yaz(x)} ⇒ {kume_yaz(y)}:  support={sup:.2f}  "
              f"confidence={conf:.2f}  lift={lift:.2f}  ({yorum})")


if __name__ == "__main__":
    main()
