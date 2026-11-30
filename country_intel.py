"""
Davlatlar haqidagi siyosiy, iqtisodiy va xalqaro tashkilotlar ma'lumotlarini boyituvchi modul.

MUHIM QOIDA: soxta "default" qiymat yo'q.
Ma'lumoti tasdiqlanmagan davlat uchun maydon None bo'ladi va frontend "—" ko'rsatadi
(ilgari hamma joyda "Davlat rahbari", "7/10" va pop*4500 formulasi chiqib qolgan edi).

Yangi davlat qo'shish: CURATED lug'atiga cca2 kodi bilan yozuv qo'shing,
so'ng `python populate_db.py` ni ishga tushiring.

Ma'lumot holati: DATA_AS_OF sanasi. Rahbarlar tez o'zgaradi — vaqti-vaqti bilan tekshiring.
"""

DATA_AS_OF = "2026-11-30"

# ---------------------------------------------------------------------------
# Xalqaro tashkilotlar a'zoligi
# ---------------------------------------------------------------------------
SCO_MEMBERS = {"UZ", "CN", "RU", "IN", "PK", "KZ", "KG", "TJ", "IR", "BY"}
NATO_MEMBERS = {
    "US", "CA", "GB", "FR", "DE", "IT", "ES", "PT", "NL", "BE", "LU", "DK", "NO", "IS",
    "TR", "GR", "PL", "CZ", "HU", "RO", "BG", "SK", "SI", "HR", "AL", "ME", "MK",
    "EE", "LV", "LT", "FI", "SE",
}
BRICS_MEMBERS = {"BR", "RU", "IN", "CN", "ZA", "EG", "ET", "IR", "AE", "ID"}
OTS_MEMBERS = {"UZ", "TR", "AZ", "KZ", "KG"}  # Turk Davlatlari Tashkiloti (to'liq a'zolar)
G7_MEMBERS = {"US", "GB", "FR", "DE", "IT", "CA", "JP"}
EU_MEMBERS = {
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE",
    "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE",
}
CSTO_MEMBERS = {"RU", "BY", "KZ", "KG", "TJ", "AM"}  # KXShT (Armaniston ishtirokini muzlatgan)

# ---------------------------------------------------------------------------
# O'zbekiston pasporti egalari uchun viza (umumiy qoida; aniq davlatlar CURATED'da)
# Manba bilan solishtiring: https://mfa.uz (viza tartiblari tez-tez o'zgaradi)
# ---------------------------------------------------------------------------
VISA_REQUIRED_GENERAL = EU_MEMBERS | {"US", "GB", "CA", "AU", "NZ", "JP", "KR", "CH", "NO", "IS"}

# ---------------------------------------------------------------------------
# Tekshirilgan (curated) ma'lumotlar
#   gdp_usd          — nominal YIM, mlrd USD (taxminan, IMF 2025 baholari asosida)
#   gdp_per_capita   — USD / kishi (taxminan)
#   stability_score  — 1..10, MUALLIF EKSPERT BAHOSI (rasmiy indeks emas)
# ---------------------------------------------------------------------------
CURATED = {
    # ----- O'zbekiston va qo'shnilar -----
    "UZ": dict(
        leader="Shavkat Mirziyoyev (Prezident)",
        government="Prezidentlik respublikasi",
        gdp_usd=115, gdp_per_capita=3100, visa_type="Mahalliy", stability_score=8,
        stability_note="Siyosiy jihatdan barqaror, iqtisodiyot yiliga ~6–7% o'sishda; islohotlar va tashqi savdo diversifikatsiyasi davom etmoqda.",
        rel_us="Strategik sheriklik muloqoti; C5+1 formati.",
        rel_eu="GSP+ savdo imtiyozlari va kengaytirilgan hamkorlik doirasi.",
    ),
    "KZ": dict(
        leader="Qosim-Jomart To'qayev (Prezident)",
        government="Prezidentlik respublikasi",
        gdp_usd=300, gdp_per_capita=14700, visa_type="Vizasiz", stability_score=7,
        stability_note="Markaziy Osiyoning eng yirik iqtisodiyoti; neft-gaz eksportiga bog'liq, ko'p vektorli tashqi siyosat.",
        rel_us="C5+1 formati, kritik minerallar bo'yicha hamkorlik.",
        rel_eu="Eng yirik savdo sherigi (YEI), kengaytirilgan hamkorlik bitimi.",
    ),
    "KG": dict(
        leader="Sadir Japarov (Prezident)",
        government="Prezidentlik respublikasi",
        gdp_usd=18, gdp_per_capita=2500, visa_type="Vizasiz", stability_score=5,
        stability_note="Kichik, pul o'tkazmalariga bog'liq iqtisodiyot; siyosiy hokimiyat prezident qo'lida markazlashgan.",
        rel_us="C5+1 formati; cheklangan iqtisodiy aloqalar.",
        rel_eu="GSP+ imtiyozlari, kengaytirilgan hamkorlik bitimi.",
    ),
    "TJ": dict(
        leader="Emomali Rahmon (Prezident)",
        government="Prezidentlik respublikasi",
        gdp_usd=16, gdp_per_capita=1600, visa_type="Vizasiz", stability_score=6,
        stability_note="Uzoq muddatli markazlashgan boshqaruv; iqtisodiyot mehnat migrantlari pul o'tkazmalariga tayanadi; Afg'oniston chegarasi xavfsizlik omili.",
        rel_us="C5+1 formati; chegara xavfsizligi bo'yicha hamkorlik.",
        rel_eu="Hamkorlik va rivojlanish dasturlari.",
    ),
    "TM": dict(
        leader="Serdar Berdimuhamedov (Prezident)",
        government="Prezidentlik respublikasi (avtoritar)",
        gdp_usd=60, gdp_per_capita=8900, visa_type="Viza kerak", stability_score=6,
        stability_note="Yopiq siyosiy tizim; iqtisodiyot tabiiy gaz eksportiga (asosan Xitoyga) juda bog'liq. YIM bahosi noaniq.",
        rel_us="C5+1 formati; cheklangan aloqalar.",
        rel_eu="Cheklangan hamkorlik; energetika bo'yicha muloqot.",
    ),
    "AF": dict(
        leader="Hibatulloh Oxundzoda (Oliy rahbar, Tolibon)",
        government="Teokratik emirlik (Tolibon hukumati; ko'pchilik davlatlar rasman tan olmagan)",
        gdp_usd=17, gdp_per_capita=400, visa_type="Viza kerak", stability_score=2,
        stability_note="Gumanitar inqiroz, sanksiyalar va xalqaro izolyatsiya; terrorizm va chegara xavfsizligi xavflari saqlanmoqda.",
        rel_us="Rasmiy diplomatik aloqalar yo'q.",
        rel_eu="Rasmiy tan olish yo'q; gumanitar yordam kanallari.",
    ),
    "AZ": dict(
        leader="Ilham Aliyev (Prezident)",
        government="Prezidentlik respublikasi",
        gdp_usd=75, gdp_per_capita=7300, visa_type="Vizasiz", stability_score=6,
        stability_note="Neft-gaz daromadlari barqarorlik beradi; Armaniston bilan tinchlik jarayoni davom etmoqda. Vizasiz rejim 2027-yil fevraligacha vaqtinchalik qoidalar bilan (har kirishda 30 kun, 3 martagacha).",
        rel_us="Energetika va xavfsizlik hamkorligi.",
        rel_eu="Gaz yetkazib beruvchi, strategik energetika sherigi.",
    ),
    "AM": dict(
        leader="Nikol Pashinyan (Bosh vazir)",
        government="Parlament respublikasi",
        gdp_usd=27, gdp_per_capita=9000, visa_type="Vizasiz", stability_score=6,
        stability_note="2026-yil iyun saylovlaridan so'ng Pashinyanning partiyasi hokimiyatni saqlab qoldi; Ozarbayjon bilan tinchlik jarayoni va G'arbga yaqinlashish.",
        rel_us="Strategik hamkorlik xartiyasi, yaqinlashuv.",
        rel_eu="Yaqinlashuv, viza liberalizatsiyasi bo'yicha muloqot.",
    ),
    "BY": dict(
        leader="Aleksandr Lukashenko (Prezident)",
        government="Prezidentlik respublikasi (avtoritar)",
        gdp_usd=75, gdp_per_capita=8000, visa_type="Vizasiz", stability_score=5,
        stability_note="Rossiya bilan chuqur integratsiya (Ittifoq davlati); G'arb sanksiyalari ostida.",
        rel_us="Sanksiyalar; aloqalar cheklangan.",
        rel_eu="Keng sanksiyalar rejimi.",
    ),
    "IR": dict(
        leader="Masud Pezeshkiyon (Prezident); Oliy rahbar — Mojtaba Xomanaiy",
        government="Islom respublikasi (teokratik)",
        gdp_usd=430, gdp_per_capita=4800, visa_type="Vizasiz", stability_score=3,
        stability_note="2026-yil fevralida AQSh–Isroil zarbalarida Ali Xomanaiy halok bo'lgan, o'rniga Mojtaba Xomanaiy saylangan; urushdan keyingi vaqtinchalik sulh, sanksiyalar. YIM — urush oldingi baho.",
        rel_us="Ochiq harbiy to'qnashuv (2026) va nozik sulh muzokaralari.",
        rel_eu="Sanksiyalar va keskin munosabatlar.",
    ),
    # ----- Yirik kuchlar -----
    "US": dict(
        leader="Donald Tramp (Prezident)",
        government="Federal prezidentlik respublikasi",
        gdp_usd=30500, gdp_per_capita=89000, visa_type="Viza kerak", stability_score=7,
        stability_note="Dunyodagi eng yirik iqtisodiyot va harbiy kuch; ichki siyosiy qutblanish yuqori, siyosat o'zgaruvchan (tariflar, immigratsiya).",
        rel_us="—",
        rel_eu="NATO orqali ittifoq; savdo tariflari bo'yicha kelishmovchiliklar.",
    ),
    "CN": dict(
        leader="Si Szinpin (Prezident, KKP Bosh kotibi)",
        government="Yagona partiyaviy sotsialistik respublika",
        gdp_usd=19400, gdp_per_capita=13800, visa_type="Vizasiz", stability_score=8,
        stability_note="Yuqori markazlashgan boshqaruv; ikkinchi eng yirik iqtisodiyot, ichki talab va ko'chmas mulk sektori bosim ostida. O'zbekiston fuqarolari uchun qisqa muddatli vizasiz rejim (30 kun).",
        rel_us="Strategik raqobat: tariflar, texnologiya cheklovlari, Tayvan masalasi.",
        rel_eu="Yirik savdo sherigi; savdo nomutanosibligi va 'de-risking' siyosati.",
    ),
    "RU": dict(
        leader="Vladimir Putin (Prezident)",
        government="Federativ yarim prezidentlik respublikasi",
        gdp_usd=2540, gdp_per_capita=17500, visa_type="Vizasiz", stability_score=4,
        stability_note="Ukrainadagi urush, G'arb sanksiyalari va harbiy xarajatlar iqtisodiyotga bosim o'tkazmoqda. Vizasiz kirishda migratsiya qoidalari qat'iylashgan.",
        rel_us="Yuqori taranglik, sanksiyalar; vaqti-vaqti bilan muzokaralar.",
        rel_eu="Keng sanksiyalar; munosabatlar keskin yomonlashgan.",
    ),
    "TR": dict(
        leader="Rajab Toyyib Erdo'g'on (Prezident)",
        government="Prezidentlik respublikasi",
        gdp_usd=1440, gdp_per_capita=16700, visa_type="Vizasiz", stability_score=5,
        stability_note="Yuqori inflyatsiya va valyuta bosimi; NATO va Turk Davlatlari Tashkiloti a'zosi, ko'p vektorli tashqi siyosat.",
        rel_us="NATO ittifoqchisi; S-400 va boshqa masalalarda kelishmovchiliklar.",
        rel_eu="Bojxona ittifoqi; a'zolik muzokaralari amalda to'xtagan.",
    ),
    "IN": dict(
        leader="Narendra Modi (Bosh vazir)",
        government="Federal parlament respublikasi",
        gdp_usd=4130, gdp_per_capita=2900, visa_type="e-Visa", stability_score=7,
        stability_note="Dunyoning eng tez o'sayotgan yirik iqtisodiyotlaridan biri; ko'p partiyaviy demokratiya, mintaqaviy xavfsizlik muammolari (Pokiston, Xitoy chegarasi).",
        rel_us="Strategik sheriklik; savdo tariflari bo'yicha muzokaralar.",
        rel_eu="Erkin savdo muzokaralari va strategik sheriklik.",
    ),
    "JP": dict(
        leader="Sanae Takaichi (Bosh vazir)",
        government="Parlament konstitutsiyaviy monarxiyasi",
        gdp_usd=4280, gdp_per_capita=34700, visa_type="Viza kerak", stability_score=8,
        stability_note="Rivojlangan, barqaror iqtisodiyot; aholi qarishi va mudofaa xarajatlarining oshishi asosiy masalalar.",
        rel_us="Xavfsizlik bo'yicha shartnoma ittifoqchisi.",
        rel_eu="Iqtisodiy sheriklik bitimi (EPA) va xavfsizlik muloqoti.",
    ),
    "KR": dict(
        leader="Li Chje Myon (Prezident)",
        government="Prezidentlik respublikasi",
        gdp_usd=1950, gdp_per_capita=37500, visa_type="Viza kerak", stability_score=7,
        stability_note="Yuqori texnologiyali eksportga asoslangan iqtisodiyot; Shimoliy Koreya bilan taranglik saqlanadi.",
        rel_us="O'zaro mudofaa shartnomasi ittifoqchisi.",
        rel_eu="Erkin savdo bitimi.",
    ),
    # ----- Yevropa -----
    "DE": dict(
        leader="Fridrix Merts (Kantsler)",
        government="Federal parlament respublikasi",
        gdp_usd=4740, gdp_per_capita=56000, visa_type="Viza kerak", stability_score=8,
        stability_note="YEI ning eng yirik iqtisodiyoti; sanoat va energetika xarajatlari bosimi, mudofaa xarajatlari oshirilmoqda.",
        rel_us="NATO ittifoqchisi.",
        rel_eu="YEI ning asosiy a'zosi.",
    ),
    "FR": dict(
        leader="Emmanuel Makron (Prezident); Bosh vazir — Sebastyen Lekornyu (2026-yil iyul holatiga)",
        government="Yarim prezidentlik respublikasi",
        gdp_usd=3200, gdp_per_capita=46500, visa_type="Viza kerak", stability_score=6,
        stability_note="Parlamentdagi bo'linish va byudjet tanqisligi sababli hukumatlar tez-tez almashmoqda.",
        rel_us="NATO ittifoqchisi.",
        rel_eu="YEI ning asosiy a'zosi.",
    ),
    "GB": dict(
        leader="Endi Bernem (Bosh vazir, 2026-yil avgust holatiga); Davlat boshlig'i — Qirol Charlz III",
        government="Parlament konstitutsiyaviy monarxiyasi",
        gdp_usd=3960, gdp_per_capita=57000, visa_type="Viza kerak", stability_score=6,
        stability_note="2026-yil iyunida Kir Starmer iste'foga chiqqandan so'ng hokimiyat almashdi; iqtisodiy o'sish sust, YEI bilan munosabatlar yaxshilanmoqda.",
        rel_us="NATO ittifoqchisi, 'maxsus munosabatlar'.",
        rel_eu="Brexitdan keyingi hamkorlik; 2026-yil 20-noyabrda ikkinchi UK–YEI sammiti.",
    ),
    "IT": dict(
        leader="Jorjia Meloni (Bosh vazir)",
        government="Parlament respublikasi",
        gdp_usd=2420, gdp_per_capita=41000, visa_type="Viza kerak", stability_score=7,
        stability_note="Yevro hududining uchinchi iqtisodiyoti; nisbatan barqaror koalitsiya, yuqori davlat qarzi.",
        rel_us="NATO ittifoqchisi.",
        rel_eu="YEI ning asoschi a'zosi.",
    ),
    "HU": dict(
        leader="Peter Madyar (Bosh vazir)",
        government="Parlament respublikasi",
        gdp_usd=230, gdp_per_capita=23500, visa_type="Viza kerak", stability_score=6,
        stability_note="2026-yil aprel saylovlarida Tisza partiyasi g'alaba qozonib, Orbanning 16 yillik hukmronligi tugadi; YEI bilan munosabatlar qayta ko'rilmoqda.",
        rel_us="NATO ittifoqchisi.",
        rel_eu="YEI a'zosi; mablag'larni qayta ochish bo'yicha muzokaralar.",
    ),
    # ----- Boshqa -----
    "CA": dict(
        leader="Mark Karni (Bosh vazir)",
        government="Federal parlament konstitutsiyaviy monarxiyasi",
        gdp_usd=2230, gdp_per_capita=53000, visa_type="Viza kerak", stability_score=8,
        stability_note="Barqaror institutlar; AQShga savdo bog'liqligi va tariflar asosiy xavf.",
        rel_us="NATO ittifoqchisi; USMCA doirasida savdo.",
        rel_eu="Keng qamrovli iqtisodiy va savdo bitimi (CETA).",
    ),
    "SA": dict(
        leader="Muhammad bin Salmon (Valiahd shahzoda, Bosh vazir); Qirol — Salmon",
        government="Mutlaq monarxiya",
        gdp_usd=1260, gdp_per_capita=34500, visa_type=None, stability_score=7,
        stability_note="Neft daromadlari va 'Vision 2030' diversifikatsiya dasturi; mintaqaviy xavfsizlik muhiti nozik.",
        rel_us="Strategik xavfsizlik va energetika hamkorligi.",
        rel_eu="Savdo va energetika sherigi.",
    ),
    "AE": dict(
        leader="Muhammad bin Zoyid Al Nahyon (Prezident)",
        government="Federal mutlaq monarxiya",
        gdp_usd=540, gdp_per_capita=50000, visa_type="Vizasiz", stability_score=8,
        stability_note="Diversifikatsiyalangan iqtisodiyot, moliya va logistika markazi; O'zbekiston fuqarolari uchun vizasiz rejim (2024-yildan).",
        rel_us="Yaqin xavfsizlik va iqtisodiy hamkorlik.",
        rel_eu="Savdo va investitsiya sherigi.",
    ),
}


def get_organizations_list(cca2: str) -> list:
    orgs = ["BMT"]
    if cca2 in SCO_MEMBERS: orgs.append("SCO")
    if cca2 in NATO_MEMBERS: orgs.append("NATO")
    if cca2 in BRICS_MEMBERS: orgs.append("BRICS")
    if cca2 in OTS_MEMBERS: orgs.append("OTS")
    if cca2 in G7_MEMBERS: orgs.append("G7")
    if cca2 in EU_MEMBERS: orgs.append("EU")
    if cca2 in CSTO_MEMBERS: orgs.append("CSTO")
    return orgs


def enrich(c: dict) -> dict:
    """
    Ustuvorlik: CURATED > countries.json dagi qiymat > umumiy qoida > None.
    None qiymat bazaga NULL bo'lib yoziladi va frontend'da "—" ko'rinadi.
    """
    cca2 = (c.get("cca2") or "").upper()
    pop = c.get("population") or 0
    cur = CURATED.get(cca2, {})

    org_list = get_organizations_list(cca2)
    org_str = ", ".join(org_list)

    gdp_usd = cur.get("gdp_usd", c.get("gdp_usd"))
    gdp_per_capita = cur.get("gdp_per_capita", c.get("gdp_per_capita"))
    if gdp_per_capita is None and gdp_usd and pop > 0:
        gdp_per_capita = round((gdp_usd * 1e9) / pop)

    # Viza: aniq yozuv -> umumiy qoida -> noma'lum (None)
    if "visa_type" in cur:
        visa_type = cur["visa_type"]
    elif c.get("visa_type"):
        visa_type = c["visa_type"]
    elif cca2 in VISA_REQUIRED_GENERAL:
        visa_type = "Viza kerak"
    else:
        visa_type = None

    rel_us = cur.get("rel_us") or c.get("rel_us")
    if not rel_us and cca2 in NATO_MEMBERS:
        rel_us = "NATO ittifoqchisi"
    rel_eu = cur.get("rel_eu") or c.get("rel_eu")
    if not rel_eu and cca2 in EU_MEMBERS:
        rel_eu = "YEI a'zosi"

    stability_note = cur.get("stability_note") or c.get("stability_note")
    if not stability_note:
        stability_note = f"A'zolik va xalqaro maqom: {org_str}"

    return {
        "gdp_usd": gdp_usd,
        "gdp_per_capita": gdp_per_capita,
        "government": cur.get("government") or c.get("government"),
        "leader": cur.get("leader") or c.get("leader"),
        "visa_type": visa_type,
        "rel_uz": org_str,  # Tashkilotlar ro'yxati shu ustunda saqlanadi (frontend filtri ishlatadi)
        "rel_us": rel_us,
        "rel_eu": rel_eu,
        "stability_score": cur.get("stability_score", c.get("stability_score")),
        "stability_note": stability_note,
    }
