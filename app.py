import streamlit as st
import random

# ---------------------------------------------------------------
# HAFTALIK İÇERİK
# Yeni ödev eklemek için bu sözlüğe '7. Ödev – <mail tarihi>' anahtarı eklemek yeterli.
# ---------------------------------------------------------------
haftalik = {
    "1. Ödev – 9 Ekim 2026": {
        "konu": "Aile, kendini tanıtma, ulaşım araçları (Wochenendaufgabe 1)",
        "teslim": "12 Ekim 2026 Pazartesi",
        "metodbox": "09.10.2026",
        "gorevler": [
            "**Çalışma Kâğıdı (Wochenendaufgabe 1):** Lukas ve ailesi metni 3 kez okunacak, ulaşım araçları yazılacak, boşluklar (bin – komme – wohne – war) doldurulacak.",
            "**Metodbox:** Ev Çalışmaları'ndaki 09.10.2026 tarihli video izlenecek.",
        ],
        "kelimeler": {
            "der Bus": "otobüs", "das Auto": "araba", "der Zug": "tren",
            "das Flugzeug": "uçak", "das Schiff": "gemi",
            "der Vater": "baba", "die Mutter": "anne", "der Hund": "köpek", "die Katze": "kedi",
            "Ich bin 9 Jahre alt.": "9 yaşındayım.",
            "Ich komme aus der Türkei.": "Türkiye'den geliyorum.",
            "Ich wohne in Denizli.": "Denizli'de oturuyorum.",
        },
        "quiz": [
            ("Ich ___ 9 Jahre alt.", ["bin", "komme", "wohne"], "bin"),
            ("Ich ___ aus der Türkei.", ["wohne", "komme", "bin"], "komme"),
            ("Ich ___ in Ankara.", ["wohne", "war", "komme"], "wohne"),
            ("'Tren' Almanca nedir?", ["der Bus", "der Zug", "das Schiff"], "der Zug"),
            ("'Köpek' Almanca nedir?", ["die Katze", "der Hund", "das Auto"], "der Hund"),
        ],
        "wordwall": [
            "https://wordwall.net/resource/108187550?wwmethod=link",
            "https://wordwall.net/resource/108188797?wwmethod=link",
            "https://wordwall.net/resource/111798200?wwmethod=link",
            "https://wordwall.net/resource/119310979?wwmethod=link",
            "https://wordwall.net/resource/120761523?wwmethod=link",
            "https://wordwall.net/resource/120767036?wwmethod=link",
        ],
    },
    "2. Ödev – 23 Ekim 2026": {
        "konu": "Hobiler, fiiller, okul dersleri (Wochenendaufgabe 2)",
        "teslim": "26 Ekim 2026 Pazartesi",
        "metodbox": "23.10.2026",
        "gorevler": [
            "**Çalışma Kâğıdı (Wochenendaufgabe 2):** Markus metni okunup RICHTIG / FALSCH işaretlenecek, fiiller (singen, sprechen, hören, lesen, schreiben, spielen) yerleştirilecek, okul dersleri yazılacak.",
            "**Metodbox:** Ev Çalışmaları'ndaki 23.10.2026 tarihli video izlenecek.",
            "**Kidzwonder:** Metodbox > Öğrenme Araçları > Kidzwonder'daki ödev yapılacak.",
        ],
        "kelimeler": {
            "singen": "şarkı söylemek", "sprechen": "konuşmak", "hören": "dinlemek",
            "lesen": "okumak", "schreiben": "yazmak", "spielen": "oynamak",
            "Deutsch": "Almanca", "Mathe": "Matematik", "Sport": "Beden eğitimi",
            "Kunst": "Görsel sanatlar", "Englisch": "İngilizce", "Musik": "Müzik",
        },
        "quiz": [
            ("Du ___ immer Popmusik.", ["hörst", "liest", "singen"], "hörst"),
            ("Wir ___ ein Lied.", ["singen", "spiele", "liest"], "singen"),
            ("Ich ___ Basketball.", ["spiele", "spielt", "spielen"], "spiele"),
            ("Markus wohnt in Köln. Doğru mu?", ["RICHTIG", "FALSCH"], "RICHTIG"),
            ("'Görsel sanatlar' dersi Almanca nedir?", ["Musik", "Kunst", "Sport"], "Kunst"),
        ],
        "wordwall": [
            "https://wordwall.net/resource/120767036?wwmethod=link",
            "https://wordwall.net/resource/120761523?wwmethod=link",
            "https://wordwall.net/resource/119310979?wwmethod=link",
            "https://wordwall.net/resource/119311374?wwmethod=link",
            "https://wordwall.net/resource/119178243?wwmethod=link",
            "https://wordwall.net/resource/63782352?wwmethod=link",
        ],
    },
    "3. Ödev – 6 Kasım 2026": {
        "konu": "Ulaşım araçları, okul dersleri, en sevdiğim ders (Wochenendaufgabe 3)",
        "teslim": "9 Kasım 2026 Pazartesi",
        "metodbox": "06.11.2026",
        "gorevler": [
            "**Çalışma Kâğıdı (Wochenendaufgabe 3):** Ulaşım cümleleri resimlerle eşleştirilecek, 'Wer mag was?' yapılacak, lerne – male – spiele – höre – singe yerleştirilecek, 'Mein Lieblingsfach ist ...' yazılacak.",
            "**Metodbox:** Ev Çalışmaları'ndaki 06.11.2026 tarihli video izlenecek.",
            "**Kidzwonder:** Metodbox > Öğrenme Araçları > Kidzwonder'daki ödev yapılacak.",
        ],
        "kelimeler": {
            "das Flugzeug": "uçak", "das Auto": "araba", "der Zug": "tren",
            "der Bus": "otobüs", "das Schiff": "gemi",
            "lerne": "öğreniyorum", "male": "resim yapıyorum", "spiele": "oynuyorum",
            "höre": "dinliyorum", "singe": "şarkı söylüyorum",
            "Mein Lieblingsfach ist Sport.": "En sevdiğim ders beden eğitimi.",
        },
        "quiz": [
            ("In Mathe ___ ich Zahlen und rechne.", ["lerne", "male", "singe"], "lerne"),
            ("In Kunst zeichne und ___ ich.", ["höre", "male", "spiele"], "male"),
            ("In Sport ___ ich mit dem Ball.", ["spiele", "singe", "lerne"], "spiele"),
            ("In Musik höre ich Musik und ___ Lieder.", ["singe", "male", "lerne"], "singe"),
            ("In den Ferien fahre ich mit dem ___ nach İzmir. (gemi)", ["Zug", "Schiff", "Bus"], "Schiff"),
        ],
        "wordwall": [
            "https://wordwall.net/resource/120767036?wwmethod=link",
            "https://wordwall.net/resource/120761523?wwmethod=link",
            "https://wordwall.net/resource/119310979?wwmethod=link",
            "https://wordwall.net/resource/119311374?wwmethod=link",
            "https://wordwall.net/resource/119178243?wwmethod=link",
            "https://wordwall.net/resource/63782352?wwmethod=link",
        ],
    },
    "4. Ödev – 13 Kasım 2026 (Ara Tatil)": {
        "konu": "Hafta sonu etkinlikleri, şehirdeki yerler (Arbeitsblatt 3)",
        "teslim": "Ara tatil dönüşü",
        "metodbox": None,
        "gorevler": [
            "**Ek Çalışma Kâğıdı (Arbeitsblatt 3):** Nazlı'nın hafta sonu metni okunup boşluklar doldurulacak, etkinlikler yazılacak, fiiller (malen, sein, erzählen, gehen, besuchen) yerleştirilecek, 'Am Sonntag ...' ile kendi günü anlatılacak.",
            "**Kidzwonder:** Metodbox > Öğrenme Araçları > Kidzwonder'daki ödev yapılacak.",
        ],
        "kelimeler": {
            "am Samstag": "cumartesi günü", "am Sonntag": "pazar günü",
            "mit meiner Familie": "ailemle", "in die Stadt": "şehre",
            "ins Kino gehen": "sinemaya gitmek", "im Park spazieren gehen": "parkta yürüyüş yapmak",
            "das Museum besuchen": "müzeyi ziyaret etmek", "ein Buch lesen": "kitap okumak",
            "Geschichten erzählen": "hikâye anlatmak", "ein Bild malen": "resim yapmak",
            "am Abend": "akşam", "zu Hause": "evde",
        },
        "quiz": [
            ("Wir ___ Geschichten.", ["erzählen", "malt", "sind"], "erzählen"),
            ("Sandra ___ ein Bild.", ["malt", "gehen", "sind"], "malt"),
            ("Mein Vater und meine Mutter ___ zu Hause.", ["sind", "ist", "malt"], "sind"),
            ("'Müzeyi ziyaret etmek' hangisi?", ["ins Kino gehen", "das Museum besuchen", "ein Buch lesen"], "das Museum besuchen"),
            ("'am Abend' ne demek?", ["sabah", "öğleden sonra", "akşam"], "akşam"),
        ],
        "wordwall": [
            "https://wordwall.net/resource/120761523?wwmethod=link",
            "https://wordwall.net/resource/120767036?wwmethod=link",
            "https://wordwall.net/resource/119311374?wwmethod=link",
            "https://wordwall.net/resource/119310979?wwmethod=link",
            "https://wordwall.net/resource/119310331?wwmethod=link",
            "https://wordwall.net/resource/119178243?wwmethod=link",
            "https://wordwall.net/resource/119179068?wwmethod=link",
        ],
    },
    "5. Ödev – 27 Kasım 2026": {
        "konu": "Okuma (Asya), yerler, fiiller, soru kelimeleri (Wochenendaufgabe 4)",
        "teslim": "30 Kasım 2026 Pazartesi",
        "metodbox": "01.12.2026",
        "gorevler": [
            "**Çalışma Kâğıdı (Wochenendaufgabe 4):** Asya metni okunup sorular Almanca cevaplanacak, yer isimleri artikelleriyle yazılacak, fiiller yerleştirilecek, soru kelimeleri (Wer, Was, Wo, Wohin, Woher) yazılacak.",
            "**Metodbox:** Ev Çalışmaları'ndaki 01.12.2026 tarihli video izlenecek.",
            "**Kidzwonder:** Metodbox > Öğrenme Araçları > Kidzwonder'daki ödev yapılacak.",
        ],
        "kelimeler": {
            "Wer?": "Kim?", "Was?": "Ne?", "Wo?": "Nerede?", "Wohin?": "Nereye?", "Woher?": "Nereden?",
            "das Kino": "sinema", "das Museum": "müze", "das Krankenhaus": "hastane", "der Zoo": "hayvanat bahçesi",
            "kommt": "geliyor", "bringt": "getiriyor", "besuchen": "ziyaret etmek",
        },
        "quiz": [
            ("___ ist Tante Semra? Sie ist in Berlin.", ["Wo", "Wohin", "Woher"], "Wo"),
            ("___ kommt Tina? Tina kommt aus München.", ["Wo", "Woher", "Was"], "Woher"),
            ("___ machst du? Ich lese ein Buch.", ["Wer", "Was", "Wo"], "Was"),
            ("___ gehst du? Ich gehe ins Kino.", ["Wohin", "Woher", "Wo"], "Wohin"),
            ("Wir ___ ins Kino und besuchen Museen.", ["gehen", "lesen", "bringt"], "gehen"),
            ("'Hastane' hangisi?", ["das Museum", "das Krankenhaus", "der Zoo"], "das Krankenhaus"),
        ],
        "wordwall": [
            "https://wordwall.net/resource/120767036?wwmethod=link",
            "https://wordwall.net/resource/120761523?wwmethod=link",
            "https://wordwall.net/resource/119310979?wwmethod=link",
            "https://wordwall.net/resource/119311374?wwmethod=link",
            "https://wordwall.net/resource/119178243?wwmethod=link",
            "https://wordwall.net/resource/63782352?wwmethod=link",
        ],
    },
    "6. Ödev – 11 Aralık 2026": {
        "konu": "Orte in der Stadt – Şehirdeki yerler, links / rechts (Wochenendaufgabe 5)",
        "teslim": "14 Aralık 2026 Pazartesi",
        "metodbox": "11.12.2026",
        "gorevler": [
            "**Çalışma Kâğıdı (Wochenendaufgabe 5):** (A) Metni oku, yerleri artikelleriyle yaz · (B) Kelime bulmacasında 5 yeri bul · (C) Karışık kelimeleri cümle yap (fiil 2. sırada!) · (D) Haritaya bakıp **links** veya **rechts** yaz.",
            "**Metodbox:** Ev Çalışmaları'ndaki 11.12.2026 tarihli video izlenecek.",
            "**Kidzwonder:** Metodbox > Öğrenme Araçları > Kidzwonder'daki ödev yapılacak.",
        ],
        "ipucu": "Almancada fiil cümlede hep **2. sırada**: *Dann **gehe** ich nach links.* · Artikellere dikkat: **der** Zoo, **der** Park, **das** Museum, **das** Kino, **die** Schule.",
        "kelimeler": {
            "der Zoo": "hayvanat bahçesi", "das Museum": "müze", "das Kino": "sinema",
            "der Park": "park", "das Hotel": "otel", "die Schule": "okul",
            "der Supermarkt": "süpermarket", "das Krankenhaus": "hastane", "der Bahnhof": "tren istasyonu",
            "links": "solda / sola", "rechts": "sağda / sağa", "zusammen": "birlikte", "dann": "sonra",
        },
        "quiz": [
            ("Hangi artikel? ___ Museum", ["der", "die", "das"], "das"),
            ("Hangi artikel? ___ Zoo", ["der", "die", "das"], "der"),
            ("Hangi artikel? ___ Schule", ["der", "die", "das"], "die"),
            ("Hangi artikel? ___ Park", ["der", "die", "das"], "der"),
            ("Doğru cümle hangisi?", ["Wir zusammen gehen ins Kino.", "Wir gehen zusammen ins Kino.", "Gehen wir zusammen Kino ins."], "Wir gehen zusammen ins Kino."),
            ("Doğru cümle hangisi?", ["Dann ich gehe nach links.", "Dann gehe ich nach links.", "Ich dann nach links gehe."], "Dann gehe ich nach links."),
            ("'rechts' ne demek?", ["sol", "sağ", "düz"], "sağ"),
            ("'der Bahnhof' ne demek?", ["hastane", "tren istasyonu", "süpermarket"], "tren istasyonu"),
        ],
        # Ödevdeki şehir haritası: üst sıra ve alt sıra (soldan sağa)
        "harita": [
            ["das Museum", "die Schule", "der Park", "der Supermarkt"],
            ["das Krankenhaus", "das Kino", "der Zoo", "der Bahnhof"],
        ],
        "wordwall": [
            "https://wordwall.net/resource/119310331?wwmethod=link",
            "https://wordwall.net/resource/21737678/links-rechts-oben-unten",
            "https://wordwall.net/resource/120767036?wwmethod=link",
            "https://wordwall.net/resource/120761523?wwmethod=link",
            "https://wordwall.net/resource/119310979?wwmethod=link",
            "https://wordwall.net/resource/119311374?wwmethod=link",
            "https://wordwall.net/resource/119178243?wwmethod=link",
            "https://wordwall.net/resource/63782352?wwmethod=link",
        ],
    },
    "7. Ödev – 25 Aralık 2026": {
        "konu": "Okuma (Leo ve Anna), heceler, haben fiili, şehrim (Wochenendaufgabe 6)",
        "teslim": "28 Aralık 2026 Pazartesi",
        "metodbox": "25.12.2026",
        "gorevler": [
            "**Çalışma Kâğıdı (Wochenendaufgabe 6):** (A) Leo ve Anna metnini oku, soruları tam cümleyle cevapla · (B) Heceleri birleştirip fiilleri yaz · (C) **haben** fiilini doğru çek · (D) Şehrini anlat (*Meine Stadt heißt … / Es gibt … / Ich gehe gern …*) ve resmini çiz.",
            "**Metodbox:** Ev Çalışmaları'ndaki 25.12.2026 tarihli video izlenecek.",
            "**Kidzwonder:** Metodbox > Öğrenme Araçları > Kidzwonder'daki ödev yapılacak.",
        ],
        "ipucu": "**haben** çekimi: ich **habe** · du **hast** · er/sie/es **hat** · wir **haben** · ihr **habt** · sie/Sie **haben**. Yazma için örnek: *Meine Stadt heißt Denizli. Es gibt einen Park und ein Kino. Ich gehe gern in den Park.*",
        "kelimeler": {
            "hören": "dinlemek", "rechnen": "hesap yapmak", "turnen": "jimnastik yapmak",
            "zeichnen": "resim çizmek", "sprechen": "konuşmak", "schreiben": "yazmak",
            "Wann?": "Ne zaman?", "am Nachmittag": "öğleden sonra", "am Abend": "akşam",
            "einen Spaziergang machen": "yürüyüş yapmak",
            "Es gibt einen Park.": "Bir park var.", "Ich gehe gern ins Kino.": "Sinemaya gitmeyi severim.",
            "Meine Stadt heißt Denizli.": "Benim şehrimin adı Denizli.",
        },
        "quiz": [
            ("Alex ___ ein Fahrrad.", ["habe", "hat", "haben"], "hat"),
            ("Wir ___ ein Buch.", ["haben", "habt", "hast"], "haben"),
            ("Ich ___ eine Katze.", ["hat", "habe", "hast"], "habe"),
            ("Du ___ einen Ball.", ["hast", "habt", "hat"], "hast"),
            ("Ihr ___ einen Hund.", ["haben", "habt", "habe"], "habt"),
            ("Hece birleştir: rech + ___", ["nen", "ben", "chen"], "nen"),
            ("Hece birleştir: schrei + ___", ["ren", "ben", "nen"], "ben"),
            ("Hece birleştir: spre + ___", ["chen", "nen", "ren"], "chen"),
            ("Wohin gehen Anna und Leo am Nachmittag?", ["Sie gehen ins Kino.", "Sie gehen in den Park.", "Sie gehen in die Schule."], "Sie gehen in den Park."),
            ("Wann gehen sie ins Kino?", ["Am Nachmittag.", "Am Abend.", "Am Samstag."], "Am Abend."),
            ("Woher kommt Anna?", ["Sie kommt aus Deutschland.", "Sie kommt aus München.", "Sie kommt aus der Türkei."], "Sie kommt aus Deutschland."),
        ],
        "wordwall": [
            "https://wordwall.net/resource/119310331?wwmethod=link",
            "https://wordwall.net/resource/21737678/links-rechts-oben-unten",
            "https://wordwall.net/resource/120767036?wwmethod=link",
            "https://wordwall.net/resource/120761523?wwmethod=link",
            "https://wordwall.net/resource/119310979?wwmethod=link",
            "https://wordwall.net/resource/119311374?wwmethod=link",
            "https://wordwall.net/resource/119178243?wwmethod=link",
            "https://wordwall.net/resource/63782352?wwmethod=link",
        ],
    },
}

EMOJI = {
    "das Museum": "🏛️", "die Schule": "🏫", "der Park": "🌳", "der Supermarkt": "🛒",
    "das Krankenhaus": "🏥", "das Kino": "🎬", "der Zoo": "🦁", "der Bahnhof": "🚉",
}

# ---------------------------------------------------------------
# SAYFA
# ---------------------------------------------------------------
st.set_page_config(page_title="Bahçeşehir 4. Sınıf Almanca", page_icon="🇩🇪", layout="wide")

st.markdown("<h1 style='text-align: center; color: #B71C1C; text-shadow: 2px 2px 4px #aaa;'>🇩🇪 Bahçeşehir 4. Sınıf Almanca Eğlence Merkezi 🇩🇪</h1>", unsafe_allow_html=True)

st.markdown("""
<div style='background-color: #fff8e1; padding: 20px; border-radius: 10px; text-align: center; margin-bottom: 20px; border-left: 5px solid #B71C1C;'>
    <p style='font-size: 18px; color: #333;'>
        Bu program, <b>Bahçeşehir 4. Sınıf Almanca</b> derslerinde ödev olarak verilen oyunları, haftanın görevlerini ve kelimelerini tek bir çatı altında toplar.
    </p>
    <p style='font-size: 16px; color: #555;'>
        Yolculukta, arabada ya da bilgisayarın olmadığı zamanlarda telefondan açıp oyun oynayarak ve mini quiz çözerek Almanca tekrar yapılabilir.
    </p>
    <p style='font-size: 16px; color: #d32f2f; font-weight: bold;'>
        🚀 Yeni ödev mailleri geldikçe listeye eklenecek. Viel Spaß! 🎉
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

haftalar = list(haftalik.keys())
secim = st.selectbox("🎯 Çalışmak istediğin ödevi seç (mail tarihine göre):", haftalar, index=len(haftalar) - 1)
h = haftalik[secim]
st.markdown("---")

# Görevler
gorev_metni = f"📌 **{secim} Görevleri** — *{h['konu']}*\n\n"
for i, g in enumerate(h["gorevler"], 1):
    gorev_metni += f"{i}️⃣ {g}\n\n"
gorev_metni += f"🗓️ **Teslim:** {h['teslim']}"
st.info(gorev_metni)
if h.get("ipucu"):
    st.success("💡 " + h["ipucu"])
if h.get("metodbox"):
    st.markdown("[🚀 Metodbox'a Gitmek İçin Tıklayın](https://metodbox.com)")

sekme_oyun, sekme_kelime, sekme_quiz, sekme_harita = st.tabs(
    ["🎮 Oyunlar", "📖 Kelimeler", "🧠 Mini Quiz", "🗺️ Links / Rechts"]
)

# --- Oyunlar ---
with sekme_oyun:
    st.subheader(f"🎮 {secim} Oyunları (Wordwall)")
    if not h["wordwall"]:
        st.write("Bu hafta için Wordwall oyun linki bulunmamaktadır.")
    for i, link in enumerate(h["wordwall"], 1):
        st.markdown(f"**{i}.** <a href='{link}' target='_blank' style='text-decoration: none; color: white; background-color: #1E88E5; padding: 8px 14px; border-radius: 6px; display: inline-block; margin-bottom: 6px;'>🎲 Oyunu Oyna</a>", unsafe_allow_html=True)
    if h.get("metodbox"):
        st.markdown(f"📺 **Video:** Metodbox › Ev Çalışmaları › **{h['metodbox']}** tarihli içerik (Metodbox'a giriş gerekir).")

# --- Kelimeler ---
with sekme_kelime:
    st.subheader("📖 Bu haftanın kelimeleri")
    goster = st.toggle("Türkçelerini göster", value=True, key=f"tr_{secim}")
    for de, tr in h["kelimeler"].items():
        st.markdown(f"🔹 **{de}**" + (f" — {tr}" if goster else ""))
    st.caption("İpucu: Türkçeleri kapat, kelimeyi sesli söyle, sonra aç ve kontrol et! 😉")

# --- Mini Quiz ---
with sekme_quiz:
    st.subheader("🧠 Mini Quiz")
    puan = 0
    cevaplanan = 0
    for i, (soru, secenekler, dogru) in enumerate(h["quiz"]):
        cevap = st.radio(f"**{i+1}.** {soru}", secenekler, index=None, key=f"q_{secim}_{i}", horizontal=True)
        if cevap is not None:
            cevaplanan += 1
            if cevap == dogru:
                puan += 1
                st.markdown("✅ **Richtig! Super!**")
            else:
                st.markdown(f"❌ **Falsch.** Doğrusu: **{dogru}**")
    if cevaplanan == len(h["quiz"]):
        st.markdown(f"### 🏆 Puanın: {puan} / {len(h['quiz'])}")
        if puan == len(h["quiz"]):
            st.balloons()

# --- Links / Rechts harita oyunu ---
with sekme_harita:
    if not h.get("harita"):
        st.write("Bu ödevde harita oyunu yok. Oynamak için yukarıdan **6. Ödev – 11 Aralık 2026**'yı seç! 🗺️")
    else:
        st.subheader("🗺️ Şehir haritası: links mi, rechts mi?")
        for sira in h["harita"]:
            cols = st.columns(len(sira))
            for c, yer in zip(cols, sira):
                c.markdown(f"<div style='text-align:center; font-size:34px'>{EMOJI.get(yer, '📍')}</div><div style='text-align:center; font-weight:bold'>{yer}</div>", unsafe_allow_html=True)
        st.caption("Haritada aynı sıradaki iki yere bak: soldaki **links**, sağdaki **rechts**.")

        # Aynı sıradaki yan yana yerlerden soru üret
        ciftler = []
        for sira in h["harita"]:
            for a in range(len(sira)):
                for b in range(len(sira)):
                    if a != b:
                        ciftler.append((sira[a], sira[b], "links" if a < b else "rechts"))

        def von(yer):
            art, isim = yer.split(" ", 1)
            return f"von der {isim}" if art == "die" else f"vom {isim}"

        k = f"harita_{secim}"
        if k not in st.session_state:
            st.session_state[k] = random.choice(ciftler)
            st.session_state[k + "_puan"] = 0
        a, b, dogru = st.session_state[k]
        soru = f"{a.split(' ',1)[0].capitalize()} {a.split(' ',1)[1]} ist ____ {von(b)}."
        st.markdown(f"### {soru}")
        c1, c2, c3 = st.columns(3)
        if c1.button("⬅️ links", use_container_width=True, key=k + "_l"):
            st.session_state[k + "_son"] = "links"
        if c2.button("rechts ➡️", use_container_width=True, key=k + "_r"):
            st.session_state[k + "_son"] = "rechts"
        if c3.button("🔄 Yeni soru", use_container_width=True, key=k + "_y"):
            st.session_state[k] = random.choice(ciftler)
            st.session_state.pop(k + "_son", None)
            st.rerun()
        son = st.session_state.get(k + "_son")
        if son:
            if son == dogru:
                st.success(f"✅ Richtig! {soru.replace('____', dogru)}")
            else:
                st.error(f"❌ Falsch. Doğrusu: {soru.replace('____', dogru)}")

# İmza
st.markdown("""
<div style='text-align: center; margin-top: 50px; padding: 20px; border-top: 2px dashed #bbb;'>
    <h3 style='color: #7f8c8d; font-family: "Arial", sans-serif; letter-spacing: 2px; text-transform: uppercase; margin-bottom: 5px;'>Sistem Mimarı</h3>
    <h1 style='color: #2c3e50; font-size: 40px; text-shadow: 2px 2px 4px rgba(0,0,0,0.2); margin: 0; font-weight: 900;'>Doç. Dr. İbrahim ÇELİK</h1>
</div>
""", unsafe_allow_html=True)
