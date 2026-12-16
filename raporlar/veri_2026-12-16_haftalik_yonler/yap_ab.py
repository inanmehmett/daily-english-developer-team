"""Yön A+B, ekip itiraz turu (17 Ara 01:45) düzeltmeleri 1-8 ve eksik durum şablonları."""
import re
import subprocess
from pathlib import Path

OUT = Path(__file__).parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

PAPER = "#FFFBF4"
INK = "#231F1A"
INK_SOFT = "#4A443C"
MUTED = "#8A8275"
ACCENT = (0xF2, 0xA9, 0x3B)
PAPER_RGB = (0xFF, 0xFB, 0xF4)
DAYS = ["Pt", "Sa", "Ça", "Pe", "Cu", "Ct", "Pz"]
BAR_LABELS = ["2 Kas", "9", "16", "23", "30", "7 Ara"]
FREE_STORIES_PER_DAY = 1
DEFAULT_WORDS_PER_STORY = 240
WEEKS_AHEAD = 4
APP_MAX_TEXT_SCALE = 1.3


def tint(t):
    r, g, b = (round(p + (a - p) * t) for p, a in zip(PAPER_RGB, ACCENT))
    return f"rgb({r},{g},{b})"


def fmt(n):
    return f"{n:,}".replace(",", ".")


def state(**kw):
    base = dict(
        free=False,
        words=0,
        stories=[],
        read_days=set(),
        first_day=0,
        bars=None,
        last_goal=None,
        notebook=0,
        vocab=[],
        quiz=(0, 0),
        goal=None,
        capsules=[],
        goal_note=None,
        next=("game-day-second-half.jpg", "İkinci Yarı", "A2"),
        streak=0,
        empty=False,
    )
    base.update(kw)
    return base


LIGHT = state(
    label="Az okuyan · ücretsiz · hedefe dokunmamış",
    free=True,
    words=242,
    stories=[("daily-life-three-stops-v2.jpg", "Dokuz Yıl Sonra", "A2")],
    read_days={3},
    bars=[0, 410, 0, 168, 0, 242],
    notebook=3,
    vocab=[("stop", "durak"), ("recognise", "tanımak"), ("still", "hâlâ")],
    quiz=(1, 4),
    goal=2,
    capsules=[2, 3, 4],
    goal_note="Geçen hafta 1 gün okudun. Bu hafta bir gün fazlasını dene.",
    streak=1,
)

HEAVY = state(
    label="Çok okuyan · Premium · hedefini tutmuş",
    words=1122,
    stories=[
        ("cover-mystery-who-ate-my-biscuits-1112.jpg", "Bisküvileri Kim Yedi?", "A1"),
        ("cover-family-show-me-your-dinner-1112.jpg", "Akşam Ne Yedin?", "A1"),
        ("one-turn-the-frame.jpg", "Kırk Yıllık Çerçeve", "B1"),
        ("one-turn-the-tin-teapot.jpg", "Çöp mü, Kutu mu?", "B1"),
    ],
    read_days={0, 1, 4, 5},
    bars=[520, 690, 610, 880, 822, 1122],
    last_goal=(3, 4),
    notebook=14,
    vocab=[("teapot", "demlik"), ("frame", "çerçeve"), ("crumbs", "kırıntı")],
    quiz=(3, 22),
    goal=5,
    capsules=[4, 5, 6],
    goal_note="Geçen hafta 4 gün okudun. Bu hafta bir gün fazlasını dene.",
    next=("coffee-shop-s1e1-the-empty-chair.jpg", "Boş Sandalye", "A2"),
    streak=2,
)

EMPTY = state(
    label="Hiç okumayan hafta · ücretsiz",
    free=True,
    empty=True,
    goal=1,
    capsules=[1, 2, 3],
)

MISSED = state(
    label="Hedefi tutmayan hafta · ücretsiz · defter 0",
    free=True,
    words=486,
    stories=[
        ("daily-life-three-stops-v2.jpg", "Dokuz Yıl Sonra", "A2"),
        ("game-day-second-half.jpg", "İkinci Yarı", "A2"),
    ],
    read_days={1, 4},
    bars=[240, 0, 480, 250, 610, 486],
    last_goal=(3, 2),
    quiz=(1, 3),
    goal=3,
    capsules=[2, 3, 4],
    goal_note="Geçen hafta 2 gün okudun. Bu hafta bir gün fazlasını dene.",
    next=("coffee-shop-s1e1-the-empty-chair.jpg", "Boş Sandalye", "A2"),
)

FIRST = state(
    label="İlk hafta · çarşamba kurdu · quiz 0",
    free=True,
    words=690,
    stories=[
        ("cover-family-show-me-your-dinner-1112.jpg", "Akşam Ne Yedin?", "A1"),
        ("cover-mystery-who-ate-my-biscuits-1112.jpg", "Bisküvileri Kim Yedi?", "A1"),
        ("daily-life-three-stops-v2.jpg", "Dokuz Yıl Sonra", "A2"),
    ],
    read_days={2, 3, 5},
    first_day=2,
    notebook=5,
    vocab=[("dinner", "akşam yemeği"), ("biscuit", "bisküvi"), ("drawer", "çekmece")],
    goal=4,
    capsules=[3, 4, 5],
    goal_note="Geçen hafta 3 gün okudun. Bu hafta bir gün fazlasını dene.",
    streak=1,
)

SEVEN = state(
    label="7 gün · Premium",
    words=2310,
    stories=[
        ("one-turn-the-frame.jpg", "Kırk Yıllık Çerçeve", "B1"),
        ("one-turn-the-tin-teapot.jpg", "Çöp mü, Kutu mu?", "B1"),
        ("coffee-shop-s1e1-the-empty-chair.jpg", "Boş Sandalye", "A2"),
        ("game-day-second-half.jpg", "İkinci Yarı", "A2"),
        ("cover-mystery-who-ate-my-biscuits-1112.jpg", "Bisküvileri Kim Yedi?", "A1"),
        ("cover-family-show-me-your-dinner-1112.jpg", "Akşam Ne Yedin?", "A1"),
        ("daily-life-three-stops-v2.jpg", "Dokuz Yıl Sonra", "A2"),
        ("one-turn-the-frame.jpg", "Kırk Yıllık Çerçeve 2", "B1"),
        ("one-turn-the-tin-teapot.jpg", "Demlik", "B1"),
    ],
    read_days=set(range(7)),
    bars=[1210, 1380, 1650, 1720, 1940, 2310],
    last_goal=(5, 7),
    notebook=21,
    vocab=[("thrift", "tutumluluk"), ("faded", "solmuş"), ("lid", "kapak")],
    quiz=(6, 41),
    goal=7,
    capsules=[5, 6, 7],
    goal_note="Her gün okudun.",
    streak=23,
)

FONTS = """
@font-face{font-family:Lora;src:url(font/Lora.ttf)}
@font-face{font-family:Lora;font-style:italic;src:url(font/LoraItalic.ttf)}
@font-face{font-family:Inter;src:url(font/Inter.ttf)}
"""


class Page:
    """Bir telefon ekranı. `scale` uygulamanın sistem yazı büyütmesi (en çok 1.3)."""

    def __init__(self, s, width=390, scale=1.0, fold=844, stacked=False):
        self.s, self.w, self.k, self.fold, self.stacked = s, width, scale, fold, stacked

    def f(self, px):
        return f"{px * self.k:.1f}px"

    # --- parçalar ---
    def cap(self, text, extra=""):
        return f'<div style="font-size:{self.f(11.5)};letter-spacing:1.4px;text-transform:uppercase;color:{MUTED};font-weight:600;{extra}">{text}</div>'

    def rule(self):
        return '<div style="height:1px;background:rgba(35,31,26,.12);margin:28px 22px"></div>'

    def lvl(self, lv):
        return f'<span style="display:inline-block;font-size:{self.f(10.5)};font-weight:700;letter-spacing:.6px;color:{INK_SOFT};border:1px solid rgba(35,31,26,.25);border-radius:6px;padding:1px 6px;margin-top:5px">{lv}</span>'

    def top(self):
        return (
            f'<div style="display:flex;align-items:center;justify-content:space-between;padding:58px 22px 0">'
            f'<div style="width:36px;font-size:22px">‹</div>'
            f'<div style="font-size:{self.f(11.5)};letter-spacing:2px;text-transform:uppercase;font-weight:600">Haftan</div>'
            f'<div style="width:36px"></div></div>'
            f'<div style="text-align:center;font-size:{self.f(13)};color:{MUTED};margin-top:2px">7–13 Aralık</div>'
        )

    def last_goal(self):
        lg = self.s["last_goal"]
        if not lg or lg[1] < lg[0]:
            return ""
        g, r = lg
        return (
            f'<div style="margin:20px 22px 0;display:flex;align-items:center;gap:10px;font-size:{self.f(14.5)};color:{INK_SOFT}">'
            f'<span style="flex:none;width:22px;height:22px;border-radius:11px;border:1.3px solid {INK};display:inline-flex;align-items:center;justify-content:center;font-size:12px;color:{INK}">✓</span>'
            f"Hedefin {g} gündü, {r} gün okudun.</div>"
        )

    def compare_line(self):
        bars = self.s["bars"]
        if not bars:
            return ""
        diff = bars[-1] - bars[-2]
        text = (
            f"Geçen haftadan {fmt(diff)} kelime fazla."
            if diff > 0 and bars[-2] > 0
            else f"Son 4 haftada {fmt(sum(bars[-4:]))} İngilizce kelime."
        )
        return f'<div style="font-size:{self.f(14.5)};margin-top:4px;color:{MUTED}">{text}</div>'

    def hero(self):
        s = self.s
        return (
            f'<div style="padding:30px 22px 0">'
            f'<div style="font-family:Lora;font-size:{self.f(76)};line-height:1;letter-spacing:-1.5px">{fmt(s["words"])}</div>'
            f'<div style="font-family:Lora;font-size:{self.f(21)};margin-top:10px">İngilizce kelime okudun</div>'
            f'<div style="font-size:{self.f(14.5)};margin-top:14px;color:{INK_SOFT}">{len(s["stories"])} hikâye · {len(s["read_days"])} okuma günü</div>'
            f"{self.compare_line()}</div>"
        )

    def strip(self):
        cells = []
        for i, d in enumerate(DAYS):
            before_install = i < self.s["first_day"]
            on = i in self.s["read_days"]
            if before_install:
                dot = '<div style="width:32px;height:32px;margin:0 auto"></div>'
            else:
                st = (
                    f"background:{INK};color:{PAPER};"
                    if on
                    else f"border:1.3px solid rgba(35,31,26,.22);"
                )
                dot = (
                    f'<div style="width:32px;height:32px;border-radius:16px;margin:0 auto;display:flex;align-items:center;justify-content:center;font-size:14px;{st}">'
                    f'{"✓" if on else ""}</div>'
                )
            label_color = "rgba(138,130,117,.45)" if before_install else MUTED
            cells.append(
                f'<div style="text-align:center;flex:1"><div style="font-size:{self.f(11.5)};color:{label_color};margin-bottom:7px">{d}</div>{dot}</div>'
            )
        return f'<div style="display:flex;padding:0 14px;margin-top:28px">{"".join(cells)}</div>'

    def stories(self):
        cover_w = 104 if self.w >= 375 else 92
        items = "".join(
            f'<div style="width:{cover_w}px;flex:none"><img src="kapak/{f}" style="width:{cover_w}px;height:{round(cover_w * 1.33)}px;object-fit:cover;border-radius:10px;display:block">'
            f'<div style="font-family:Lora;font-size:{self.f(14)};line-height:1.25;margin-top:8px">{t}</div>{self.lvl(lv)}</div>'
            for f, t, lv in self.s["stories"]
        )
        return (
            self.rule()
            + self.cap("Bitirdiğin hikâyeler", "padding:0 22px 14px")
            + f'<div style="display:flex;gap:14px;overflow:hidden;padding:0 22px">{items}</div>'
        )

    def hope(self):
        s = self.s
        if s["stories"]:
            per_day = len(s["stories"]) / len(s["read_days"])
            words_per_story = s["words"] / len(s["stories"])
        else:
            per_day, words_per_story = FREE_STORIES_PER_DAY, DEFAULT_WORDS_PER_STORY
        if s["free"]:
            per_day = min(per_day, FREE_STORIES_PER_DAY)
        stories = round(s["goal"] * per_day * WEEKS_AHEAD)
        words = round(stories * words_per_story / 100) * 100
        return (
            f"Haftada {s['goal']} gün okursan dört hafta sonra yaklaşık {stories} hikâye, "
            f"{fmt(words)} İngilizce kelime okumuş olursun."
        )

    def capsules(self):
        out = []
        for c in self.s["capsules"]:
            sel = c == self.s["goal"]
            st = f"background:{INK};color:{PAPER};" if sel else f"background:{PAPER};color:{INK};"
            out.append(
                f'<div style="flex:1;text-align:center;border-radius:999px;padding:12px 0;font-weight:600;font-size:{self.f(15.5)};{st}">{c} gün</div>'
            )
        direction = "column" if self.stacked else "row"
        return f'<div style="display:flex;flex-direction:{direction};gap:10px;padding:0 22px">{"".join(out)}</div>'

    def goal_card(self, margin_top=30):
        s = self.s
        note = (
            f'<div style="padding:8px 26px 0;font-size:{self.f(14.5)};text-align:center;color:{INK_SOFT}">{s["goal_note"]}</div>'
            if s["goal_note"]
            else ""
        )
        return (
            f'<div style="margin:{margin_top}px 14px 0;background:{tint(0.1)};border-radius:26px;padding:26px 0 26px">'
            f'<div style="font-family:Lora;font-size:{self.f(24)};text-align:center;line-height:1.2;padding:0 18px">14–20 Aralık için hedefin</div>'
            f"{note}<div style=\"height:20px\"></div>{self.capsules()}"
            f'<div style="font-family:Lora;font-style:italic;font-size:{self.f(17)};line-height:1.45;padding:22px 24px 0;text-align:center">{self.hope()}</div>'
            "</div>"
        )

    def next_stop(self, margin_top=14):
        ns = self.s["next"]
        return (
            f'<div style="margin:{margin_top}px 14px 0;display:flex;gap:14px;align-items:center;border:1.2px solid rgba(35,31,26,.12);border-radius:22px;padding:12px">'
            f'<img src="kapak/{ns[0]}" style="flex:none;width:62px;height:82px;object-fit:cover;border-radius:10px">'
            f'<div style="flex:1;min-width:0">{self.cap("Sıradaki durak", "font-size:" + self.f(10.5))}'
            f'<div style="font-family:Lora;font-size:{self.f(18)};margin-top:4px">{ns[1]}</div>{self.lvl(ns[2])}</div>'
            f'<div style="flex:none;border:1.4px solid {INK};border-radius:999px;padding:10px 20px;font-weight:600;font-size:{self.f(16)}">Oku</div>'
            "</div>"
        )

    def streak(self):
        if self.s["streak"] < 2:
            return ""
        return f'<div style="padding:18px 22px 0;font-size:{self.f(14)};color:{MUTED};text-align:center">{self.s["streak"]} günlük seri</div>'

    def notebook(self):
        s = self.s
        if s["notebook"] == 0:
            return ""
        chips = "".join(
            f'<div style="flex:1;background:rgba(35,31,26,.045);border-radius:14px;padding:12px 12px 11px">'
            f'<div style="font-family:Lora;font-size:{self.f(17)}">{w}</div>'
            f'<div style="font-size:{self.f(12.5)};color:{MUTED};margin-top:2px">{m}</div></div>'
            for w, m in s["vocab"]
        )
        direction = "column" if self.stacked else "row"
        return (
            self.rule()
            + f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:10px;padding:0 22px 14px">{self.cap("Defterine eklediklerin")}'
            f'<div style="flex:none;font-size:{self.f(13.5)};color:{INK_SOFT}">{s["notebook"]} kelime ›</div></div>'
            f'<div style="display:flex;flex-direction:{direction};gap:10px;padding:0 22px">{chips}</div>'
        )

    def bars_and_quiz(self):
        s = self.s
        parts = []
        if s["bars"]:
            mx = max(max(s["bars"]), 1)
            cols = []
            for i, v in enumerate(s["bars"]):
                last = i == len(s["bars"]) - 1
                h = max(3, round(v / mx * 88))
                color = INK if last else "rgba(35,31,26,.16)"
                val = f'<div style="font-size:{self.f(12)};font-weight:600;margin-bottom:5px">{fmt(v)}</div>' if last else ""
                cols.append(
                    f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:{round(96 + 24 * self.k)}px">{val}'
                    f'<div style="width:22px;height:{h}px;background:{color};border-radius:4px 4px 1px 1px"></div>'
                    f'<div style="font-size:{self.f(11)};color:{MUTED};margin-top:7px;white-space:nowrap">{BAR_LABELS[i]}</div></div>'
                )
            parts.append(self.cap("Son 6 hafta · okunan kelime", "padding:0 22px 6px"))
            parts.append(f'<div style="display:flex;padding:0 18px">{"".join(cols)}</div>')
        if s["quiz"][0]:
            pad = "16px" if s["bars"] else "0"
            parts.append(
                f'<div style="padding:{pad} 22px 0;font-size:{self.f(14.5)};color:{INK_SOFT}">{s["quiz"][0]} quiz, {s["quiz"][1]} doğru cevap</div>'
            )
        return self.rule() + "".join(parts) if parts else ""

    def fold_line(self):
        return (
            f'<div style="position:absolute;left:0;right:0;top:{self.fold}px;border-top:1.5px dashed rgba(200,60,40,.55)">'
            f'<span style="position:absolute;right:10px;top:-18px;font-size:10px;color:rgba(200,60,40,.8)">ilk ekran sonu</span></div>'
        )

    def render(self):
        if self.s["empty"]:
            body = (
                self.top()
                + f'<div style="font-family:Lora;font-size:{self.f(34)};line-height:1.15;padding:34px 22px 0">Yeni hafta, yeni hikâye</div>'
                + self.next_stop(26)
                + self.goal_card(16)
            )
        else:
            body = (
                self.top()
                + self.last_goal()
                + self.hero()
                + self.strip()
                + self.stories()
                + self.goal_card()
                + self.next_stop()
                + self.streak()
                + self.notebook()
                + self.bars_and_quiz()
            )
        return (
            f'<div style="width:{self.w}px;background:{PAPER};color:{INK};font-family:Inter;position:relative;overflow:hidden;border-radius:34px;box-shadow:0 2px 14px rgba(0,0,0,.12)">'
            f'{body}<div style="height:40px"></div>{self.fold_line()}</div>'
        )


def board(title, note, pages):
    cols = "".join(f'<div><div class="ct">{label}</div>{page.render()}</div>' for label, page in pages)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONTS}
*{{box-sizing:border-box}}
body{{margin:0;background:#EFE6D8;font-family:Inter;color:#2B2620;display:inline-block}}
.w{{padding:30px 34px 40px}} .h{{font-family:Lora;font-size:30px}} .n{{font-size:14px;color:#6E665A;margin:6px 0 22px;max-width:820px;line-height:1.45}}
.row{{display:flex;gap:34px;align-items:flex-start}} .ct{{font-weight:700;font-size:15px;margin:0 0 10px 6px;max-width:390px}}
</style><script>addEventListener('load',()=>{{const m=document.createElement('meta');m.id='size';m.content=document.body.scrollWidth+'x'+document.body.scrollHeight;document.head.appendChild(m)}})</script>
</head><body><div class="w"><div class="h">{title}</div><div class="n">{note}</div><div class="row">{cols}</div></div></body></html>"""


def render_png(name, html):
    path = OUT / f"{name}.html"
    path.write_text(html, encoding="utf-8")
    dom = subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=3000", "--window-size=2400,4000", "--dump-dom", path.as_uri()],
        capture_output=True, text=True, check=True,
    ).stdout
    w, h = map(int, re.search(r'id="size" content="(\d+)x(\d+)"', dom).groups())
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=3000",
         "--force-device-scale-factor=2", f"--window-size={w},{h}", f"--screenshot={OUT / (name + '.png')}", path.as_uri()],
        capture_output=True, check=True,
    )
    print(name, w, h)


ORDER_NOTE = (
    "Sıra: büyük sayı → şerit → hikâyeler → hedef kartı → sıradaki durak → defter → 6 hafta ve quiz. "
    "Hedef halkası kalktı. Seri yalnız 2 gün ve üstünde. Kesik kırmızı çizgi: iPhone 15'te ilk ekranın sonu."
)

render_png("yon_ab_az_cok", board(
    "Yön A+B · az okuyan ve çok okuyan",
    ORDER_NOTE + " Az okuyan hedefe dokunmadığı için üstte \"Hedefin…\" satırı yok.",
    [(LIGHT["label"], Page(LIGHT)), (HEAVY["label"], Page(HEAVY))],
))
render_png("yon_ab_bos_hafta", board(
    "Yön A+B · hiç okumayan hafta",
    "Büyük sayı, şerit, hikâyeler, defter ve çubuklar yok. Başlık ve hemen sıradaki durak. Hedef önerisi 1 gün; "
    "tahmin ücretsiz okurun gün başına 1 hikâyesi ve hikâye başına ortalama 240 kelimeyle.",
    [(EMPTY["label"], Page(EMPTY))],
))
render_png("yon_ab_hedef_tutmadi", board(
    "Yön A+B · hedefi tutmayan hafta",
    "Hedefi 3 gündü, 2 gün okudu. \"Kaçırdın\" yok, üst satır gizli; yalnız okunan günler söyleniyor. "
    "Defter 0 olduğu için defter bölümü gizli.",
    [(MISSED["label"], Page(MISSED))],
))
render_png("yon_ab_ilk_hafta", board(
    "Yön A+B · ilk hafta",
    "Çarşamba kurdu: Pt ve Sa için daire çizilmiyor. 6 hafta çubukları, \"Son 4 hafta\" ve \"Geçen haftadan\" satırları gizli. "
    "Quiz 0 olduğu için quiz satırı da gizli.",
    [(FIRST["label"], Page(FIRST))],
))
render_png("yon_ab_7_gun", board(
    "Yön A+B · 7 gün okuyan",
    "Kapsüller 7'de kesiliyor (5, 6, 7). Hedef notu: \"Her gün okudun.\"",
    [(SEVEN["label"], Page(SEVEN))],
))
render_png("yon_ab_se_buyuk_yazi", board(
    "Yön A+B · iPhone SE (320 pt), en büyük yazı",
    f"Uygulama sistem yazısını en çok {APP_MAX_TEXT_SCALE} katına büyütüyor (AppTypography.maxSystemTextScale). "
    "Kapsüller ve defter kartları alt alta. Kesik çizgi: SE'de ilk ekranın sonu (568 pt).",
    [("Çok okuyan · SE · 1.3×", Page(HEAVY, width=320, scale=APP_MAX_TEXT_SCALE, fold=568, stacked=True)),
     ("Az okuyan · SE · 1.3×", Page(LIGHT, width=320, scale=APP_MAX_TEXT_SCALE, fold=568, stacked=True))],
))
