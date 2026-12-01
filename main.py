"""
Akmal Keldiyorov — dasturchi portfolio sayti.
FastHTML + HTMX + Tailwind CSS (CDN), hammasi bitta faylda.

O'rnatish:        pip install python-fasthtml
Ishga tushirish:  python main.py   ->  http://localhost:5001
"""
from datetime import datetime, timezone, timedelta

from fasthtml.common import *

# ───────────────────────── SOZLAMALAR ─────────────────────────
ISM = "Akmal Keldiyorov"
IM, FAMILIYA = ISM.split(maxsplit=1)
KASB = "Python Backend dasturchi"
TELEGRAM = "https://t.me/Akmal_2803"
GITHUB = "https://github.com/Akmal-2803"
EMAIL = "akmal.backend@gmail.com"

TZ = timezone(timedelta(hours=5))  # Toshkent vaqti (UTC+5)

# Formadan kelgan xabarlar shu ro'yxatda (server xotirasida) saqlanadi
XABARLAR: list[dict] = []

# ───────────────────────── MA'LUMOTLAR ─────────────────────────
STEK = [
    ("🐍", "Python", "Asosiy tilim"),
    ("⚡", "FastAPI", "API yaratish"),
    ("🪶", "SQLite", "Oddiy ma'lumotlar bazasi"),
    ("🔀", "Git & GitHub", "Kod versiyalari"),
    ("🔌", "REST API", "So'rov va javoblar"),
    ("🛡️", "Pydantic", "Ma'lumotlarni tekshirish"),
    ("🌐", "HTMX", "Yengil interaktivlik"),
    ("🐧", "Linux terminal", "Buyruqlar qatori"),
]

KATEGORIYALAR = ["Hammasi", "Backend", "AI", "Bot"]

# Loyihalar hozircha yo'q, shuning uchun sayt ularni avtomatik yashiradi.
# Loyiha qo'shsangiz — "Loyihalar" bo'limi, menyu havolasi va filtrlar o'zi paydo bo'ladi.
# Namuna (izohni olib tashlab, o'zingiznikini yozing):
LOYIHALAR: list[dict] = [
    # {"nom": "Todo API", "kat": "Backend",
    #  "tavsif": "FastAPI va SQLite asosidagi vazifalar ro'yxati API'si.",
    #  "teglar": ["FastAPI", "SQLite"],
    #  "havola": "https://github.com/Akmal-2803/todo-api"},
]

# ───────────────────────── CSS ─────────────────────────
CSS = """
html{scroll-behavior:smooth;scroll-padding-top:5rem}
body{background:#050508;font-family:'Inter',system-ui,sans-serif;min-height:100vh}
.mono{font-family:'JetBrains Mono',ui-monospace,monospace}

/* Fon: setka va neon sharlar */
.bg-grid{position:fixed;inset:0;z-index:-3;pointer-events:none;
  background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),
                   linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);
  background-size:48px 48px;
  -webkit-mask-image:radial-gradient(ellipse at 50% 30%,#000 30%,transparent 75%);
  mask-image:radial-gradient(ellipse at 50% 30%,#000 30%,transparent 75%)}
.orb{position:fixed;z-index:-2;border-radius:9999px;filter:blur(110px);opacity:.33;
  pointer-events:none;animation:suzish 14s ease-in-out infinite}
.orb-1{width:480px;height:480px;background:#00f0ff;top:-120px;left:-120px}
.orb-2{width:520px;height:520px;background:#8b5cf6;top:30%;right:-180px;animation-delay:-5s}
.orb-3{width:420px;height:420px;background:#ff2bd6;bottom:-160px;left:25%;animation-delay:-9s;opacity:.2}
@keyframes suzish{0%,100%{transform:translate(0,0)}50%{transform:translate(40px,-50px)}}

/* Fondagi suzib aylanib yuruvchi 3D belgilar */
.fl-wrap{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden}
.fl{position:absolute;font-family:'Orbitron',sans-serif;font-weight:900;opacity:.17;
  animation:uchish ease-in-out infinite}
.fl0{color:#00f0ff;text-shadow:0 0 26px #00f0ff}
.fl1{color:#8b5cf6;text-shadow:0 0 26px #8b5cf6}
.fl2{color:#ff2bd6;text-shadow:0 0 26px #ff2bd6}
@keyframes uchish{
  0%{transform:perspective(700px) translate3d(0,0,0) rotateX(0) rotateY(0)}
  50%{transform:perspective(700px) translate3d(28px,-70px,0) rotateX(180deg) rotateY(180deg)}
  100%{transform:perspective(700px) translate3d(0,0,0) rotateX(360deg) rotateY(360deg)}}

/* Hero: haqiqiy 3D qatlamli, aylanuvchi harflar */
.l3d-wrap{display:inline-block;margin:0 .03em;animation:suz 4s ease-in-out infinite}
.l3d{display:inline-block;position:relative;transform-style:preserve-3d;
  font-family:'Orbitron',sans-serif;font-weight:900;animation:aylan 9s ease-in-out infinite}
.l3d-k{position:absolute;left:0;top:0;line-height:inherit}
.l3d-f{display:block;position:relative;color:#f0ffff;
  text-shadow:0 0 28px rgba(0,240,255,.7),0 0 64px rgba(139,92,246,.45)}
@keyframes suz{0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
@keyframes aylan{
  0%{transform:perspective(800px) rotateY(0) rotateX(8deg)}
  35%{transform:perspective(800px) rotateY(18deg) rotateX(-4deg)}
  60%{transform:perspective(800px) rotateY(-14deg) rotateX(6deg)}
  78%,100%{transform:perspective(800px) rotateY(360deg) rotateX(8deg)}}

/* Glassmorphism */
.glass{background:linear-gradient(145deg,rgba(255,255,255,.07),rgba(255,255,255,.02));
  -webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);
  border:1px solid rgba(255,255,255,.09);border-radius:1.25rem;
  box-shadow:0 8px 32px rgba(0,0,0,.35)}
.glass-hover{transition:transform .35s ease,border-color .35s ease,box-shadow .35s ease}
.glass-hover:hover{transform:translateY(-6px);border-color:rgba(0,240,255,.5);
  box-shadow:0 0 0 1px rgba(0,240,255,.15),0 12px 50px rgba(0,240,255,.14),0 0 80px rgba(139,92,246,.14)}
.nav-glass{background:rgba(5,5,8,.65);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);
  border-bottom:1px solid rgba(255,255,255,.07)}

/* Neon gradient matn */
.grad-text{background:linear-gradient(90deg,#00f0ff,#8b5cf6,#ff2bd6,#00f0ff);background-size:200% auto;
  -webkit-background-clip:text;background-clip:text;color:transparent;animation:yaltirash 6s linear infinite}
@keyframes yaltirash{to{background-position:200% center}}

/* Navigatsiya havolalari */
.nav-link{position:relative;font-size:.92rem;color:#cbd5e1;transition:color .3s}
.nav-link::after{content:"";position:absolute;left:0;bottom:-6px;height:2px;width:0;
  background:linear-gradient(90deg,#00f0ff,#8b5cf6);transition:width .3s}
.nav-link:hover{color:#67e8f9}
.nav-link:hover::after{width:100%}

/* Tugmalar */
.btn-neon,.btn-ghost{display:inline-flex;align-items:center;justify-content:center;gap:.5rem;
  padding:.9rem 1.75rem;border-radius:.9rem;font-weight:700;cursor:pointer;transition:all .35s ease}
.btn-neon{color:#050508;border:0;background:linear-gradient(90deg,#00f0ff,#8b5cf6 55%,#ff2bd6);
  background-size:200% auto;box-shadow:0 0 24px rgba(0,240,255,.35)}
.btn-neon:hover{background-position:100% center;transform:translateY(-3px);box-shadow:0 0 38px rgba(139,92,246,.6)}
.btn-neon:disabled{opacity:.6;cursor:wait;transform:none}
.btn-ghost{color:#e2e8f0;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.03)}
.btn-ghost:hover{border-color:#00f0ff;color:#00f0ff;transform:translateY(-3px);box-shadow:0 0 24px rgba(0,240,255,.25)}

/* Filtr tugmalari */
.filter-btn{padding:.55rem 1.3rem;border-radius:9999px;border:1px solid rgba(255,255,255,.12);
  background:rgba(255,255,255,.04);color:#cbd5e1;font-weight:600;font-size:.9rem;cursor:pointer;transition:all .3s}
.filter-btn:hover{border-color:#00f0ff;color:#00f0ff;box-shadow:0 0 18px rgba(0,240,255,.25)}
.filter-btn.active{color:#050508;border-color:transparent;
  background:linear-gradient(90deg,#00f0ff,#8b5cf6);box-shadow:0 0 24px rgba(0,240,255,.4)}

/* Teglar */
.chip{font-size:.72rem;padding:.2rem .6rem;border-radius:9999px;background:rgba(255,255,255,.06);
  border:1px solid rgba(255,255,255,.08);color:#94a3b8}
.kat{font-size:.75rem;font-weight:700;padding:.25rem .7rem;border-radius:9999px}
.kat-backend{color:#00f0ff;background:rgba(0,240,255,.1);border:1px solid rgba(0,240,255,.3)}
.kat-ai{color:#ff6bea;background:rgba(255,43,214,.1);border:1px solid rgba(255,43,214,.3)}
.kat-bot{color:#a78bfa;background:rgba(139,92,246,.12);border:1px solid rgba(139,92,246,.35)}

/* Forma maydonlari */
.lbl{display:block;margin-bottom:.4rem;font-size:.85rem;font-weight:600;color:#94a3b8}
.inp{width:100%;padding:.85rem 1rem;border-radius:.85rem;background:rgba(255,255,255,.05);
  border:1px solid rgba(255,255,255,.1);color:#f1f5f9;outline:none;transition:all .3s;font:inherit}
.inp::placeholder{color:#64748b}
.inp:focus{border-color:#00f0ff;box-shadow:0 0 0 3px rgba(0,240,255,.15),0 0 24px rgba(0,240,255,.2)}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:2px solid #00f0ff;outline-offset:3px}

/* Xabarnomalar */
.alert{display:flex;gap:.75rem;align-items:flex-start;padding:1rem 1.25rem;border-radius:1rem;animation:kirish .5s ease both}
.alert-ok{background:rgba(34,197,94,.12);border:1px solid rgba(34,197,94,.45);color:#86efac;
  box-shadow:0 0 30px rgba(34,197,94,.15)}
.alert-err{background:rgba(239,68,68,.12);border:1px solid rgba(239,68,68,.45);color:#fca5a5}

/* Boshqa animatsiyalar */
@keyframes kirish{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
@keyframes nabz{0%,100%{opacity:1}50%{opacity:.35}}
.karta{animation:kirish .5s ease both}
.hero-in{animation:kirish .9s ease both}
.dot{width:.5rem;height:.5rem;border-radius:9999px;background:#22c55e;box-shadow:0 0 10px #22c55e;
  animation:nabz 2s infinite}
.term-dot{width:.7rem;height:.7rem;border-radius:9999px;display:inline-block}
.cursor{display:inline-block;width:.55rem;height:1.05rem;background:#00f0ff;vertical-align:-3px;
  animation:nabz 1s steps(2) infinite}

@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
}
"""

hdrs = (
    Script(src="https://cdn.tailwindcss.com"),
    Link(rel="preconnect", href="https://fonts.googleapis.com"),
    Link(rel="stylesheet",
         href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800"
              "&family=JetBrains+Mono:wght@400;600&family=Orbitron:wght@900&display=swap"),
    Style(CSS),
)

# pico=False — standart Pico CSS o'chiriladi, dizayn to'liq Tailwind + o'z CSS'imizda
app, rt = fast_app(pico=False, hdrs=hdrs, bodykw={"class": "text-slate-200 antialiased"})


# ───────────────────────── 3D HARFLAR ─────────────────────────
QATLAM = 9  # harf qalinligi: nechta qatlam


def harf_3d(belgi: str, i: int):
    """Bitta harfni orqadan oldinga taxlangan qatlamlar bilan yasaydi (haqiqiy 3D qalinlik)."""
    qatlamlar = []
    for k in range(QATLAM, 0, -1):
        t = (k - 1) / (QATLAM - 1)  # 0 = oldi (cyan), 1 = orqasi (to'q binafsha)
        rang = f"rgb({int(59 * t)},{int(200 - 190 * t)},{int(224 - 86 * t)})"
        qatlamlar.append(Span(belgi, aria_hidden="true", cls="l3d-k",
                              style=f"transform:translateZ({-k * 0.03:.2f}em);color:{rang}"))
    return Span(
        Span(*qatlamlar, Span(belgi, cls="l3d-f", aria_hidden="true"),
             cls="l3d", style=f"animation-delay:{-i * 0.7}s"),
        cls="l3d-wrap", style=f"animation-delay:{-i * 0.5}s")


# (belgi, chapdan %, tepadan %, o'lcham rem, davomiylik s)
UCHUVCHI = [("{", 8, 12, 7, 22), ("}", 88, 18, 6, 26), ("<", 15, 62, 5, 18), (">", 80, 70, 8, 30),
            ("/", 50, 8, 5, 20), ("Py", 70, 40, 4, 24), ("#", 30, 85, 6, 17), ("()", 92, 88, 5, 21),
            ("=", 5, 38, 6, 19), (";", 60, 92, 7, 23), ("0", 42, 50, 5, 27), ("1", 20, 25, 4, 16)]


def uchuvchi_harflar():
    return Div(*[Span(b, aria_hidden="true", cls=f"fl fl{i % 3}",
                      style=f"left:{x}%;top:{y}%;font-size:{s}rem;animation-duration:{d}s;animation-delay:-{i * 2}s")
                 for i, (b, x, y, s, d) in enumerate(UCHUVCHI)],
               cls="fl-wrap")


# ───────────────────────── UMUMIY KOMPONENTLAR ─────────────────────────
def navbar():
    havolalar = [("Bosh sahifa", "/#bosh"), ("Texnologiyalar", "/#stek")]
    if LOYIHALAR:
        havolalar.append(("Loyihalar", "/#loyihalar"))
    havolalar += [("Aloqa", "/#aloqa"), ("Xabarlar", "/xabarlar")]
    return Header(
        Nav(
            A(Span("<", cls="text-cyan-400"), IM, Span("/>", cls="text-fuchsia-400"),
              href="/", cls="mono font-bold text-xl"),
            Div(*[A(t, href=h, cls="nav-link") for t, h in havolalar], cls="hidden md:flex items-center gap-8"),
            A("Bog'lanish", href="/#aloqa", cls="btn-neon !py-2 !px-5 text-sm hidden md:inline-flex"),
            # Mobil menyu
            Details(
                Summary("☰", cls="cursor-pointer list-none text-2xl text-cyan-300"),
                Div(*[A(t, href=h, cls="nav-link") for t, h in havolalar],
                    cls="glass absolute right-0 top-12 p-5 flex flex-col gap-4 w-56"),
                cls="md:hidden relative"),
            cls="max-w-6xl mx-auto px-5 h-16 flex items-center justify-between"),
        cls="nav-glass sticky top-0 z-50")


def footer():
    return Footer(
        Div(P(f"© {datetime.now(TZ).year} {ISM}. FastHTML, HTMX va Tailwind bilan yaratilgan.",
              cls="text-sm text-slate-500"),
            Div(A("Telegram", href=TELEGRAM, target="_blank", cls="nav-link"),
                A("GitHub", href=GITHUB, target="_blank", cls="nav-link"),
                cls="flex gap-6"),
            cls="max-w-6xl mx-auto px-5 py-8 flex flex-col sm:flex-row gap-4 items-center justify-between"),
        cls="border-t border-white/5 mt-10")


def sahifa(sarlavha, *kontent):
    """Barcha sahifalar uchun umumiy qobiq: fon, uchuvchi harflar, navbar, kontent, footer."""
    return (Title(sarlavha),
            Div(cls="bg-grid"), Div(cls="orb orb-1"), Div(cls="orb orb-2"), Div(cls="orb orb-3"),
            uchuvchi_harflar(), navbar(), *kontent, footer())


def bolim_sarlavhasi(sarlavha, izoh):
    return Div(H2(sarlavha, cls="grad-text text-3xl sm:text-4xl font-extrabold"),
               P(izoh, cls="mt-3 text-slate-400 max-w-xl mx-auto"),
               cls="text-center mb-12")


# ───────────────────────── BO'LIMLAR ─────────────────────────
def hero():
    asosiy_tugma = (A("Loyihalarni ko'rish", href="/#loyihalar", cls="btn-neon") if LOYIHALAR
                    else A("Texnologiyalarim", href="/#stek", cls="btn-neon"))
    terminal = Div(
        Div(Span(cls="term-dot bg-red-400"), Span(cls="term-dot bg-yellow-400 mx-2"),
            Span(cls="term-dot bg-green-400"),
            Span("terminal", cls="mono text-xs text-slate-500 ml-4"),
            cls="flex items-center px-5 py-3 border-b border-white/10"),
        Div(
            P(Span("$ ", cls="text-fuchsia-400"), "uvicorn main:app --reload"),
            P(Span("✔ ", cls="text-green-400"), "Application startup complete"),
            P(Span("→ ", cls="text-cyan-400"), "Yangi loyihaga tayyorman", Span(cls="cursor ml-1")),
            cls="mono text-sm p-5 space-y-2 text-slate-300 text-left"),
        cls="glass overflow-hidden hero-in max-w-xl mx-auto mt-14", style="animation-delay:.5s")
    return Section(
        Div(
            Div(Span(cls="dot"), "Hamkorlik va yangi imkoniyatlar uchun ochiqman",
                cls="hero-in inline-flex items-center gap-2 px-4 py-1.5 rounded-full glass text-sm text-slate-300"),
            H1(*[harf_3d(ch, i) for i, ch in enumerate(IM.upper())], aria_label=ISM,
               cls="hero-in mt-8 select-none",
               style="font-size:clamp(3.4rem,15vw,9rem);line-height:1.15;animation-delay:.1s"),
            Div(FAMILIYA, cls="hero-in grad-text text-2xl sm:text-4xl font-bold mt-2",
                style="animation-delay:.2s"),
            P(KASB, cls="hero-in mt-2 text-lg text-slate-300", style="animation-delay:.25s"),
            P("Python va FastAPI yordamida toza, tez va ishonchli backend yechimlar quraman. "
              "API, ma'lumotlar bazasi va server mantiqi — mening ish maydonim.",
              cls="hero-in mt-6 text-lg text-slate-400 max-w-2xl mx-auto", style="animation-delay:.3s"),
            Div(asosiy_tugma, A("Bog'lanish", href="/#aloqa", cls="btn-ghost"),
                cls="hero-in mt-9 flex flex-wrap justify-center gap-4", style="animation-delay:.4s"),
            terminal,
            cls="text-center"),
        id="bosh", cls="max-w-6xl mx-auto px-5 pt-14 pb-24 sm:pt-20")


def stek_bolimi():
    return Section(
        bolim_sarlavhasi("Texnologiyalar steki", "Ishlatadigan asboblarim."),
        Div(*[Div(Div(ikon, cls="text-4xl mb-3"),
                  Div(nom, cls="font-bold text-slate-100"),
                  Div(izoh, cls="text-xs text-slate-400 mt-1"),
                  cls="glass glass-hover p-5 text-center") for ikon, nom, izoh in STEK],
            cls="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-4"),
        id="stek", cls="max-w-6xl mx-auto px-5 py-20")


def filtr_tugmalari(faol: str):
    return Div(*[Button(k, hx_get=f"/loyihalar?kat={k}", hx_target="#loyihalar-blok", hx_swap="innerHTML",
                        cls="filter-btn" + (" active" if k == faol else ""))
                 for k in KATEGORIYALAR],
               cls="flex flex-wrap justify-center gap-3 mb-10")


def loyiha_kartasi(p: dict, i: int):
    return Article(
        Div(Span(p["kat"], cls=f"kat kat-{p['kat'].lower()}"), cls="flex items-center justify-between"),
        H3(p["nom"], cls="mt-5 text-xl font-bold text-slate-100"),
        P(p["tavsif"], cls="mt-2 text-sm text-slate-400 leading-relaxed flex-1"),
        Div(*[Span(t, cls="chip") for t in p.get("teglar", [])], cls="mt-5 flex flex-wrap gap-2"),
        A("Kodni ko'rish", href=p["havola"], target="_blank", cls="nav-link mt-5 self-start")
        if p.get("havola") else None,
        cls="glass glass-hover karta p-6 flex flex-col", style=f"animation-delay:{i * 70}ms")


def loyihalar_royxati(kat: str = "Hammasi"):
    """HTMX shu qismni almashtiradi: filtr tugmalari + kartochkalar."""
    if kat not in KATEGORIYALAR:
        kat = "Hammasi"
    tanlangan = [p for p in LOYIHALAR if kat == "Hammasi" or p["kat"] == kat]
    if tanlangan:
        ichki = Div(*[loyiha_kartasi(p, i) for i, p in enumerate(tanlangan)],
                    cls="grid sm:grid-cols-2 lg:grid-cols-3 gap-6")
    else:
        ichki = Div(P("Bu kategoriyada hozircha loyiha yo'q.", cls="text-slate-400"),
                    cls="glass karta p-10 text-center")
    return filtr_tugmalari(kat), ichki


def loyihalar_bolimi():
    return Section(
        bolim_sarlavhasi("Loyihalarim", "Kategoriyani tanlang — sahifa yangilanmaydi."),
        Div(*loyihalar_royxati(), id="loyihalar-blok"),
        id="loyihalar", cls="max-w-6xl mx-auto px-5 py-20")


def aloqa_bolimi():
    kontaktlar = [("✈️", "Telegram", TELEGRAM.replace("https://", ""), TELEGRAM),
                  ("💻", "GitHub", GITHUB.replace("https://", ""), GITHUB),
                  ("✉️", "Email", EMAIL, f"mailto:{EMAIL}")]
    forma = Form(
        Div(Label("Ismingiz", fr="ism", cls="lbl"),
            Input(id="ism", name="ism", placeholder="Ismingizni kiriting", required=True,
                  maxlength="60", cls="inp")),
        Div(Label("Aloqa (Telegram yoki telefon)", fr="aloqa", cls="lbl"),
            Input(id="aloqa", name="aloqa", placeholder="@username yoki +998 90 123 45 67",
                  required=True, maxlength="80", cls="inp")),
        Div(Label("Xabar", fr="xabar", cls="lbl"),
            Textarea(id="xabar", name="xabar", rows="5", placeholder="Xabaringizni yozing...",
                     required=True, maxlength="1500", cls="inp resize-none")),
        Button("Xabarni yuborish", type="submit", cls="btn-neon w-full"),
        Div(id="forma-natija"),
        hx_post="/kontakt", hx_target="#forma-natija", hx_swap="innerHTML", hx_disabled_elt="find button",
        # Muvaffaqiyatli yuborilsa, forma tozalanadi
        hx_on__after_request="if (event.detail.xhr.responseText.includes('alert-ok')) this.reset()",
        cls="glass p-6 sm:p-8 space-y-5 lg:col-span-3")
    chap = Div(
        *[A(Span(ikon, cls="text-2xl"),
            Div(Div(nom, cls="font-bold text-slate-100"), Div(matn, cls="text-sm text-slate-400")),
            href=url, target="_blank", cls="glass glass-hover p-5 flex items-center gap-4")
          for ikon, nom, matn, url in kontaktlar],
        cls="lg:col-span-2 space-y-4")
    return Section(
        bolim_sarlavhasi("Bog'lanish", "Taklif yoki savolingiz bormi? Yozing, javob beraman."),
        Div(chap, forma, cls="grid lg:grid-cols-5 gap-6"),
        id="aloqa", cls="max-w-5xl mx-auto px-5 py-20")


# ───────────────────────── MARSHRUTLAR ─────────────────────────
@rt("/", methods=["GET"])
def bosh_sahifa():
    bolimlar = [hero(), stek_bolimi()]
    if LOYIHALAR:
        bolimlar.append(loyihalar_bolimi())
    bolimlar.append(aloqa_bolimi())
    return sahifa(f"{ISM} — {KASB}", Main(*bolimlar))


@rt("/loyihalar", methods=["GET"])
def loyihalarni_filtrlash(kat: str = "Hammasi"):
    # HTMX so'rovi: faqat kerakli bo'lak qaytariladi
    return loyihalar_royxati(kat)


@rt("/kontakt", methods=["POST"])
def kontakt_yuborish(ism: str = "", aloqa: str = "", xabar: str = ""):
    ism, aloqa, xabar = ism.strip(), aloqa.strip(), xabar.strip()
    if not (ism and aloqa and xabar):
        return Div(Span("⚠", cls="text-xl"), Span("Iltimos, barcha maydonlarni to'ldiring."),
                   cls="alert alert-err")
    XABARLAR.append({"ism": ism[:60], "aloqa": aloqa[:80], "xabar": xabar[:1500],
                     "vaqt": datetime.now(TZ).strftime("%d.%m.%Y %H:%M:%S")})
    return Div(Span("✓", cls="text-xl font-bold"),
               Div(P("Xabaringiz muvaffaqiyatli yuborildi!", cls="font-semibold"),
                   P(f"Rahmat, {ism}. Tez orada siz bilan bog'lanaman.", cls="text-sm opacity-80")),
               cls="alert alert-ok")


def xabarlar_royxati():
    if not XABARLAR:
        return Div(Div("📭", cls="text-5xl mb-4"),
                   P("Hozircha xabarlar yo'q.", cls="font-semibold text-slate-200"),
                   P("Bosh sahifadagi aloqa formasidan xabar yuboring — u shu yerda paydo bo'ladi.",
                     cls="text-sm text-slate-400 mt-1"),
                   A("Formaga o'tish", href="/#aloqa", cls="btn-ghost mt-6"),
                   cls="glass p-10 text-center flex flex-col items-center")
    return Div(
        P(f"Jami xabarlar: {len(XABARLAR)}", cls="text-sm text-slate-400 mb-4"),
        Div(*[Article(
            Div(Div(H3(x["ism"], cls="font-bold text-slate-100"),
                    P(x["aloqa"], cls="mono text-sm text-cyan-300"), cls="min-w-0"),
                Span(x["vaqt"], cls="mono text-xs text-slate-500 shrink-0"),
                cls="flex flex-wrap items-start justify-between gap-3"),
            P(x["xabar"], cls="mt-4 text-slate-300 whitespace-pre-wrap break-words"),
            cls="glass glass-hover karta p-6") for x in reversed(XABARLAR)],
            cls="space-y-4"))


@rt("/xabarlar", methods=["GET"])
def xabarlar_sahifasi():
    return sahifa("Xabarlar",
                  Main(Section(
                      Div(H1("Kelgan xabarlar", cls="grad-text text-3xl sm:text-5xl font-extrabold"),
                          P("Ro'yxat har 5 soniyada o'zi yangilanadi.", cls="mt-3 text-slate-400"),
                          cls="mb-10"),
                      Div(xabarlar_royxati(), id="xabarlar-royxat", hx_get="/xabarlar/royxat",
                          hx_trigger="every 5s", hx_swap="innerHTML"),
                      A("← Bosh sahifaga qaytish", href="/", cls="btn-ghost mt-10"),
                      cls="max-w-3xl mx-auto px-5 py-16 min-h-[70vh]")))


@rt("/xabarlar/royxat", methods=["GET"])
def xabarlar_yangilash():
    return xabarlar_royxati()


# ───────────────────────── ISHGA TUSHIRISH ─────────────────────────
if __name__ == "__main__":
    serve()