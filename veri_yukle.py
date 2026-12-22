"""
Veri setlerini yükleyen yardımcı fonksiyonlar.

veri/groceries.csv
    Groceries veri seti (Hahsler, Hornik & Reutterer, 2006; R "arules" paketi).
    Gerçek bir süpermarketin 30 günlük kasa kayıtları: 9835 alışveriş, 169 ürün.
    Her satır bir sepet, ürünler virgülle ayrılmış. Başlık satırı yok.
    Kaynak: https://github.com/stedy/Machine-Learning-with-R-datasets

veri/ornek_5_islem.csv
    Sunumdaki 5 işlemlik örnek tablo (slayt 10).

Groceries'teki ürün adları İngilizce. Sunumda Türkçe görünmesi için aşağıdaki
URUN_TR sözlüğüyle çevriliyor. Orijinal adları görmek için turkce=False verin.
"""

import csv
from pathlib import Path

VERI = Path(__file__).parent / "veri"

URUN_TR = {
    "Instant food products": "Hazır gıda", "UHT-milk": "Uzun ömürlü süt",
    "abrasive cleaner": "Krem temizleyici", "artif. sweetener": "Tatlandırıcı",
    "baby cosmetics": "Bebek kozmetiği", "baby food": "Bebek maması", "bags": "Poşet",
    "baking powder": "Kabartma tozu", "bathroom cleaner": "Banyo temizleyici",
    "beef": "Dana eti", "berries": "Orman meyvesi", "beverages": "İçecekler",
    "bottled beer": "Şişe bira", "bottled water": "Şişe su", "brandy": "Konyak",
    "brown bread": "Kepekli ekmek", "butter": "Tereyağı", "butter milk": "Ayran",
    "cake bar": "Kek", "candles": "Mum", "candy": "Şeker (bonbon)",
    "canned beer": "Kutu bira", "canned fish": "Balık konservesi",
    "canned fruit": "Meyve konservesi", "canned vegetables": "Sebze konservesi",
    "cat food": "Kedi maması", "cereals": "Kahvaltılık gevrek", "chewing gum": "Sakız",
    "chicken": "Tavuk", "chocolate": "Çikolata", "chocolate marshmallow": "Çikolatalı marshmallow",
    "citrus fruit": "Narenciye", "cleaner": "Temizleyici", "cling film/bags": "Streç film/torba",
    "cocoa drinks": "Kakaolu içecek", "coffee": "Kahve", "condensed milk": "Yoğunlaştırılmış süt",
    "cooking chocolate": "Mutfak çikolatası", "cookware": "Mutfak gereci", "cream": "Krema",
    "cream cheese": "Krem peynir", "curd": "Lor", "curd cheese": "Lor peyniri",
    "decalcifier": "Kireç çözücü", "dental care": "Ağız bakımı", "dessert": "Tatlı",
    "detergent": "Deterjan", "dish cleaner": "Bulaşık deterjanı", "dishes": "Tabak-çanak",
    "dog food": "Köpek maması", "domestic eggs": "Yumurta",
    "female sanitary products": "Kadın hijyen ürünü", "finished products": "Hazır ürün",
    "fish": "Balık", "flour": "Un", "flower (seeds)": "Çiçek tohumu",
    "flower soil/fertilizer": "Toprak/gübre", "frankfurter": "Sosis (frankfurter)",
    "frozen chicken": "Dondurulmuş tavuk", "frozen dessert": "Dondurulmuş tatlı",
    "frozen fish": "Dondurulmuş balık", "frozen fruits": "Dondurulmuş meyve",
    "frozen meals": "Dondurulmuş yemek", "frozen potato products": "Dondurulmuş patates",
    "frozen vegetables": "Dondurulmuş sebze", "fruit/vegetable juice": "Meyve/sebze suyu",
    "grapes": "Üzüm", "hair spray": "Saç spreyi", "ham": "Jambon",
    "hamburger meat": "Kıyma", "hard cheese": "Sert peynir", "herbs": "Yeşillik",
    "honey": "Bal", "house keeping products": "Ev bakım ürünü", "hygiene articles": "Hijyen ürünü",
    "ice cream": "Dondurma", "instant coffee": "Hazır kahve", "jam": "Reçel",
    "ketchup": "Ketçap", "kitchen towels": "Kağıt havlu", "kitchen utensil": "Mutfak aleti",
    "light bulbs": "Ampul", "liqueur": "Likör", "liquor": "Sert içki",
    "liquor (appetizer)": "Aperitif", "liver loaf": "Ciğer ezmesi",
    "long life bakery product": "Paketli unlu mamul", "make up remover": "Makyaj temizleyici",
    "male cosmetics": "Erkek kozmetiği", "margarine": "Margarin", "mayonnaise": "Mayonez",
    "meat": "Et", "meat spreads": "Et ezmesi", "misc. beverages": "Diğer içecekler",
    "mustard": "Hardal", "napkins": "Peçete", "newspapers": "Gazete",
    "nut snack": "Kuruyemiş atıştırmalık", "nuts/prunes": "Kuruyemiş/kuru erik", "oil": "Sıvı yağ",
    "onions": "Soğan", "organic products": "Organik ürün", "organic sausage": "Organik sucuk",
    "other vegetables": "Diğer sebzeler", "packaged fruit/vegetables": "Paketli meyve/sebze",
    "pasta": "Makarna", "pastry": "Hamur işi", "pet care": "Evcil hayvan bakımı",
    "photo/film": "Fotoğraf/film", "pickled vegetables": "Turşu", "pip fruit": "Elma/armut",
    "popcorn": "Patlamış mısır", "pork": "Domuz eti", "pot plants": "Saksı bitkisi",
    "potato products": "Patates ürünü", "preservation products": "Konserve malzemesi",
    "processed cheese": "Eritme peynir", "prosecco": "Prosecco",
    "pudding powder": "Puding tozu", "ready soups": "Hazır çorba",
    "red/blush wine": "Kırmızı şarap", "rice": "Pirinç", "roll products": "Rulo ürün",
    "rolls/buns": "Sandviç ekmeği", "root vegetables": "Kök sebzeler",
    "rubbing alcohol": "Tuvalet ispirtosu", "rum": "Rom", "salad dressing": "Salata sosu",
    "salt": "Tuz", "salty snack": "Tuzlu atıştırmalık", "sauces": "Soslar", "sausage": "Sucuk/sosis",
    "seasonal products": "Mevsimlik ürün", "semi-finished bread": "Yarı pişmiş ekmek",
    "shopping bags": "Alışveriş poşeti", "skin care": "Cilt bakımı",
    "sliced cheese": "Dilim peynir", "snack products": "Atıştırmalık", "soap": "Sabun",
    "soda": "Gazlı içecek", "soft cheese": "Yumuşak peynir", "softener": "Yumuşatıcı",
    "sound storage medium": "CD/kaset", "soups": "Çorba", "sparkling wine": "Köpüklü şarap",
    "specialty bar": "Bar (atıştırmalık)", "specialty cheese": "Özel peynir",
    "specialty chocolate": "Özel çikolata", "specialty fat": "Özel yağ",
    "specialty vegetables": "Özel sebze", "spices": "Baharat", "spread cheese": "Sürülebilir peynir",
    "sugar": "Toz şeker", "sweet spreads": "Tatlı ezme", "syrup": "Şurup", "tea": "Çay",
    "tidbits": "Çerez", "toilet cleaner": "Tuvalet temizleyici",
    "tropical fruit": "Tropikal meyve", "turkey": "Hindi", "vinegar": "Sirke",
    "waffles": "Gofret", "whipped/sour cream": "Krem şanti/ekşi krema", "whisky": "Viski",
    "white bread": "Beyaz ekmek", "white wine": "Beyaz şarap", "whole milk": "Tam yağlı süt",
    "yogurt": "Yoğurt", "zwieback": "Peksimet",
}


def groceries_yukle(turkce: bool = True) -> list[list[str]]:
    """Groceries veri setini sepet listesi olarak döndürür."""
    sepetler = []
    with (VERI / "groceries.csv").open(encoding="utf-8") as f:
        for satir in csv.reader(f):
            urunler = [u.strip() for u in satir if u.strip()]
            if turkce:
                urunler = [URUN_TR.get(u, u) for u in urunler]
            sepetler.append(urunler)
    return sepetler


def ornek_yukle() -> list[tuple[str, list[str]]]:
    """Sunumdaki 5 işlemlik tabloyu (TID, ürünler) listesi olarak döndürür."""
    with (VERI / "ornek_5_islem.csv").open(encoding="utf-8") as f:
        okuyucu = csv.DictReader(f)
        return [(r["TID"], r["Urunler"].split(";")) for r in okuyucu]
