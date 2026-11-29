# Katalog a seed logika pro 10 efektů/fontů jména a 10 barev jména v Dungeon Shopu
from pathlib import Path
from django.conf import settings


def _make_effect_svg(slug: str, symbol: str, label: str, border_color: str, accent_color: str, font_family: str = "Georgia, serif", extra_style: str = "") -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">
  <defs>
    <radialGradient id="bg_{slug}" cx="50%" cy="40%" r="65%">
      <stop offset="0%" stop-color="#221a35"/>
      <stop offset="65%" stop-color="#130e1e"/>
      <stop offset="100%" stop-color="#07050c"/>
    </radialGradient>
    <filter id="glow_{slug}">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feComposite in="SourceGraphic" in2="b" operator="over"/>
    </filter>
  </defs>
  <rect x="14" y="14" width="228" height="228" rx="28" fill="url(#bg_{slug})" stroke="{border_color}" stroke-width="6"/>
  <rect x="26" y="26" width="204" height="204" rx="20" fill="none" stroke="{accent_color}" stroke-width="1.8" stroke-dasharray="6 4" opacity="0.65"/>
  <circle cx="128" cy="112" r="56" fill="#0d0915" stroke="{accent_color}" stroke-width="2.5" opacity="0.85"/>
  <text x="128" y="130" text-anchor="middle" fill="{accent_color}" font-family="{font_family}" font-size="56" filter="url(#glow_{slug})" style="{extra_style}">{symbol}</text>
  <rect x="34" y="182" width="188" height="34" rx="10" fill="#0d0914" stroke="{border_color}" stroke-width="1.8"/>
  <text x="128" y="204" text-anchor="middle" fill="#f3e8ff" font-family="Cinzel, Georgia, serif" font-weight="700" font-size="16" letter-spacing="1.5">{label}</text>
</svg>"""


def _make_color_svg(slug: str, label: str, primary_hex: str, secondary_hex: str, border_color: str, is_rainbow: bool = False) -> str:
    if is_rainbow:
        grad = f"""<linearGradient id="col_{slug}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f43f5e"/>
      <stop offset="25%" stop-color="#fbbf24"/>
      <stop offset="50%" stop-color="#10b981"/>
      <stop offset="75%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>"""
    else:
        grad = f"""<linearGradient id="col_{slug}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{primary_hex}"/>
      <stop offset="100%" stop-color="{secondary_hex}"/>
    </linearGradient>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">
  <defs>
    <radialGradient id="bg_{slug}" cx="50%" cy="40%" r="65%">
      <stop offset="0%" stop-color="#221a35"/>
      <stop offset="65%" stop-color="#130e1e"/>
      <stop offset="100%" stop-color="#07050c"/>
    </radialGradient>
    {grad}
    <filter id="glow_{slug}">
      <feGaussianBlur stdDeviation="5" result="b"/>
      <feComposite in="SourceGraphic" in2="b" operator="over"/>
    </filter>
  </defs>
  <rect x="14" y="14" width="228" height="228" rx="28" fill="url(#bg_{slug})" stroke="{border_color}" stroke-width="6"/>
  <rect x="26" y="26" width="204" height="204" rx="20" fill="none" stroke="url(#col_{slug})" stroke-width="2" opacity="0.65"/>
  <!-- Krystal kapky barvy -->
  <polygon points="128,44 176,104 128,166 80,104" fill="url(#col_{slug})" stroke="#ffffff" stroke-width="2.5" filter="url(#glow_{slug})"/>
  <polygon points="128,54 156,102 128,148 100,102" fill="#ffffff" opacity="0.22"/>
  <rect x="34" y="182" width="188" height="34" rx="10" fill="#0d0914" stroke="{border_color}" stroke-width="1.8"/>
  <text x="128" y="204" text-anchor="middle" fill="url(#col_{slug})" font-family="Cinzel, Georgia, serif" font-weight="800" font-size="16" letter-spacing="1.5">{label}</text>
</svg>"""


# 10 efektů a fontů na jméno postavy
NAME_EFFECTS_CATALOG = [
    {
        "slug": "efekt_ztucneni",
        "name": "Kovářské ztučnění",
        "rarity": "basic",
        "cost": 100,
        "css_class": "char-fx-bold",
        "description": "Výrazné, těžké ztučnění písma s kovovým stínem.",
        "svg": _make_effect_svg("efekt_ztucneni", "Aa", "ZTUČNĚNÍ", "#94a3b8", "#f8fafc", "Georgia, serif", "font-weight: 900;"),
    },
    {
        "slug": "efekt_podtrzeni",
        "name": "Královské podtržení",
        "rarity": "basic",
        "cost": 100,
        "css_class": "char-fx-underline",
        "description": "Čestné podtržení jména postavy s dekorativní linkou.",
        "svg": _make_effect_svg("efekt_podtrzeni", "Aa", "PODTRŽENÍ", "#94a3b8", "#e2e8f0", "Georgia, serif", "text-decoration: underline;"),
    },
    {
        "slug": "efekt_elfsky_rukopis",
        "name": "Elfský rukopis",
        "rarity": "basic",
        "cost": 100,
        "css_class": "char-fx-elven-script",
        "description": "Elegantní nakloněné kaligrafické písmo starých elfských kronik.",
        "svg": _make_effect_svg("efekt_elfsky_rukopis", "𝒜𝒶", "ELFSKÝ FONT", "#94a3b8", "#a7f3d0", "Palatino Linotype, Georgia, serif", "font-style: italic;"),
    },
    {
        "slug": "efekt_runove_kapitalky",
        "name": "Runové kapitálky",
        "rarity": "rare",
        "cost": 200,
        "css_class": "char-fx-runic-caps",
        "description": "Kamenné trpasličí kapitálky s rozšířenými rozestupy znaků.",
        "svg": _make_effect_svg("efekt_runove_kapitalky", "ᚱᚢᚾ", "KAPITÁLKY", "#38bdf8", "#7dd3fc", "Cinzel, Copperplate, Georgia, serif", "letter-spacing: 3px; font-weight: 800;"),
    },
    {
        "slug": "efekt_goticky_pergamen",
        "name": "Gotický pergamen",
        "rarity": "rare",
        "cost": 200,
        "css_class": "char-fx-gothic",
        "description": "Starobylý kronikářský font s ostrými patkami a hlubokým stínem.",
        "svg": _make_effect_svg("efekt_goticky_pergamen", "𝔄𝔞", "GOTICKÝ FONT", "#38bdf8", "#bae6fd", "Cinzel Decorative, Book Antiqua, Georgia, serif", "font-weight: 800;"),
    },
    {
        "slug": "efekt_prolinani",
        "name": "Stínové prolínání",
        "rarity": "rare",
        "cost": 200,
        "css_class": "char-fx-fade",
        "description": "Jméno postavy plynule dýchá a prolíná se mezi světlem a stínem.",
        "svg": _make_effect_svg("efekt_prolinani", "◐", "PROLÍNÁNÍ", "#38bdf8", "#93c5fd", "Georgia, serif", "opacity: 0.85;"),
    },
    {
        "slug": "efekt_blikani",
        "name": "Mystický třpyt (Blikání)",
        "rarity": "epic",
        "cost": 350,
        "css_class": "char-fx-blink",
        "description": "Magické pulzování a blikání jména jako arkánní maják.",
        "svg": _make_effect_svg("efekt_blikani", "✦", "BLIKÁNÍ", "#a855f7", "#e879f9", "Cinzel, Georgia, serif", "font-weight: 800;"),
    },
    {
        "slug": "efekt_plamenna_zare",
        "name": "Plamenná aura (Záře)",
        "rarity": "epic",
        "cost": 350,
        "css_class": "char-fx-glow",
        "description": "Intenzivní magická aura a záře obklopující každé písmeno jména.",
        "svg": _make_effect_svg("efekt_plamenna_zare", "☀", "AURA ZÁŘE", "#a855f7", "#f0abfc", "Cinzel, Georgia, serif", "font-weight: 800;"),
    },
    {
        "slug": "efekt_levitace",
        "name": "Chvění sfér (Levitace)",
        "rarity": "epic",
        "cost": 350,
        "css_class": "char-fx-float",
        "description": "Jméno postavy se jemně vznáší v prostoru s astrálním písmem.",
        "svg": _make_effect_svg("efekt_levitace", "≋", "LEVITACE", "#a855f7", "#c084fc", "Cinzel, Georgia, serif", "font-weight: 800;"),
    },
    {
        "slug": "efekt_prastary_atarax",
        "name": "Prastarý hlas Ataraxu",
        "rarity": "legendary",
        "cost": 500,
        "css_class": "char-fx-ancient-legend",
        "description": "Legendární královské písmo s korunkovým podtržením, pulzující aurou a mystickým třpytem.",
        "svg": _make_effect_svg("efekt_prastary_atarax", "♛", "HLAS ATARAXU", "#eab308", "#fde047", "Cinzel Decorative, Cinzel, Georgia, serif", "font-weight: 900;"),
    },
]


# 10 barev písma ve jméně postavy
NAME_COLORS_CATALOG = [
    {
        "slug": "barva_stribrna_ocel",
        "name": "Stříbrná ocel",
        "rarity": "basic",
        "cost": 100,
        "css_class": "char-col-silver",
        "hex_preview": "#e2e8f0",
        "description": "Chladná barva leštěné rytířské oceli.",
        "svg": _make_color_svg("barva_stribrna_ocel", "STŘÍBRNÁ OCEL", "#f8fafc", "#94a3b8", "#94a3b8"),
    },
    {
        "slug": "barva_krvavy_rubin",
        "name": "Krvavý rubín",
        "rarity": "basic",
        "cost": 100,
        "css_class": "char-col-ruby",
        "hex_preview": "#ef4444",
        "description": "Sytě rudá barva válečného rubínu a prolité krve.",
        "svg": _make_color_svg("barva_krvavy_rubin", "KRVAVÝ RUBÍN", "#f87171", "#dc2626", "#94a3b8"),
    },
    {
        "slug": "barva_lesni_smaragd",
        "name": "Lesní smaragd",
        "rarity": "basic",
        "cost": 100,
        "css_class": "char-col-emerald",
        "hex_preview": "#10b981",
        "description": "Svěží smaragdově zelená barva prastarých hvozdů.",
        "svg": _make_color_svg("barva_lesni_smaragd", "LESNÍ SMARAGD", "#34d399", "#059669", "#94a3b8"),
    },
    {
        "slug": "barva_mrazivy_safir",
        "name": "Mrazivý safír",
        "rarity": "rare",
        "cost": 200,
        "css_class": "char-col-sapphire",
        "hex_preview": "#38bdf8",
        "description": "Jasná ledově modrá barva severského safíru.",
        "svg": _make_color_svg("barva_mrazivy_safir", "MRAZIVÝ SAFÍR", "#7dd3fc", "#0284c7", "#38bdf8"),
    },
    {
        "slug": "barva_cisarske_zlato",
        "name": "Císařské zlato",
        "rarity": "rare",
        "cost": 200,
        "css_class": "char-col-gold",
        "hex_preview": "#fbbf24",
        "description": "Zářivě zlatá barva královských pokladnic.",
        "svg": _make_color_svg("barva_cisarske_zlato", "CÍSAŘSKÉ ZLATO", "#fde047", "#d97706", "#38bdf8"),
    },
    {
        "slug": "barva_temny_ametyst",
        "name": "Temný ametyst",
        "rarity": "rare",
        "cost": 200,
        "css_class": "char-col-amethyst",
        "hex_preview": "#c084fc",
        "description": "Tajemná fialová barva temné esence a černokněžníků.",
        "svg": _make_color_svg("barva_temny_ametyst", "TEMNÝ AMETYST", "#d8b4fe", "#9333ea", "#38bdf8"),
    },
    {
        "slug": "barva_draci_jantar",
        "name": "Dračí jantar",
        "rarity": "epic",
        "cost": 350,
        "css_class": "char-col-amber",
        "hex_preview": "#f97316",
        "description": "Žhavý oranžovo-zlatý odstín dračího dechu.",
        "svg": _make_color_svg("barva_draci_jantar", "DRAČÍ JANTAR", "#fdba74", "#ea580c", "#a855f7"),
    },
    {
        "slug": "barva_astralni_ruzova",
        "name": "Astrální růžová",
        "rarity": "epic",
        "cost": 350,
        "css_class": "char-col-astral-pink",
        "hex_preview": "#f472b6",
        "description": "Jiskřivá růžovo-purpurová barva hvězdných mlhovin.",
        "svg": _make_color_svg("barva_astralni_ruzova", "ASTRÁLNÍ RŮŽOVÁ", "#fbcfe8", "#db2777", "#a855f7"),
    },
    {
        "slug": "barva_prizracna_tyrkysova",
        "name": "Přízračná tyrkysová",
        "rarity": "epic",
        "cost": 350,
        "css_class": "char-col-spectral-cyan",
        "hex_preview": "#2dd4bf",
        "description": "Spektrální tyrkysová záře zásvětních plamenů.",
        "svg": _make_color_svg("barva_prizracna_tyrkysova", "TYRKYSOVÁ", "#99f6e4", "#0d9488", "#a855f7"),
    },
    {
        "slug": "barva_duhova_esence",
        "name": "Duhová esence Ataraxu",
        "rarity": "legendary",
        "cost": 500,
        "css_class": "char-col-prismatic",
        "hex_preview": "linear-gradient(90deg, #f43f5e, #fbbf24, #10b981, #38bdf8, #c084fc)",
        "description": "Legendární živoucí barva, která plynule mění odstíny všech sfér Ataraxu.",
        "svg": _make_color_svg("barva_duhova_esence", "DUHOVÁ ESENCE", "#fde047", "#c084fc", "#eab308", is_rainbow=True),
    },
]


def ensure_name_cosmetics_assets() -> None:
    """Vygeneruje SVG náhledy pro 10 efektů jména a 10 barev jména do MEDIA_ROOT."""
    try:
        media_root = Path(settings.MEDIA_ROOT)

        effects_dir = media_root / "esence_items" / "name_effects"
        effects_dir.mkdir(parents=True, exist_ok=True)
        for item in NAME_EFFECTS_CATALOG:
            fpath = effects_dir / f"{item['slug']}.svg"
            if not fpath.exists():
                fpath.write_text(item["svg"].strip(), encoding="utf-8")

        colors_dir = media_root / "esence_items" / "name_colors"
        colors_dir.mkdir(parents=True, exist_ok=True)
        for item in NAME_COLORS_CATALOG:
            fpath = colors_dir / f"{item['slug']}.svg"
            if not fpath.exists():
                fpath.write_text(item["svg"].strip(), encoding="utf-8")
    except Exception:
        pass


def seed_name_cosmetics_to_db(shop_model=None) -> dict:
    """
    Nahraje nebo aktualizuje všech 10 efektů jména a 10 barev jména v Esence_Items_Shop.
    Lze volat z management commandu, standalone skriptu i z Django datové migrace.
    """
    ensure_name_cosmetics_assets()

    if shop_model is None:
        from player_site_app.models import Esence_Items_Shop
        shop_model = Esence_Items_Shop

    created_effects = 0
    updated_effects = 0
    created_colors = 0
    updated_colors = 0

    for item in NAME_EFFECTS_CATALOG:
        rel_image = f"esence_items/name_effects/{item['slug']}.svg"
        obj, created = shop_model.objects.update_or_create(
            name=item["name"],
            category="name_effects",
            defaults={
                "cost": item["cost"],
                "rarity": item["rarity"],
                "css_class": item["css_class"],
                "image": rel_image,
            },
        )
        if created:
            created_effects += 1
        else:
            updated_effects += 1

    for item in NAME_COLORS_CATALOG:
        rel_image = f"esence_items/name_colors/{item['slug']}.svg"
        obj, created = shop_model.objects.update_or_create(
            name=item["name"],
            category="name_colors",
            defaults={
                "cost": item["cost"],
                "rarity": item["rarity"],
                "css_class": item["css_class"],
                "image": rel_image,
            },
        )
        if created:
            created_colors += 1
        else:
            updated_colors += 1

    return {
        "created_effects": created_effects,
        "updated_effects": updated_effects,
        "created_colors": created_colors,
        "updated_colors": updated_colors,
        "total_effects": len(NAME_EFFECTS_CATALOG),
        "total_colors": len(NAME_COLORS_CATALOG),
    }

