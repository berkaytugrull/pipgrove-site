#!/usr/bin/env python3
"""Build the static blog (English + other languages) and the sitemap.

Posts live in content/blog/*.md: header lines (key: value, `faq: Q | A` may
repeat, optional `lang: pt|tr|de|ja`), a line with `---`, then Markdown. English posts go
to blog/<slug>/, other languages to <lang>/blog/<slug>/. Each language gets its
own index. A post can embed an interactive tool with
<div class="tool" data-tool="sugar-calc"></div> (see assets/tools.js).
Run: python3 tools/build_blog.py   Needs: pip install markdown
"""
import html
import json
import pathlib
import re
from datetime import date

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://pipgrove.com"


def app_link(ct):
    return f"https://apps.apple.com/app/pipgrove-quit-sugar-cravings/id6831633288?pt=129745812&amp;ct={ct}"


def play_link(medium):
    # assets/ga.js rewrites utm_campaign to the visitor's channel (pinterest, google...)
    return f"https://play.google.com/store/apps/details?id=com.berkaytugrul.pipgrove&amp;utm_source=pipgrove_web&amp;utm_medium={medium}&amp;utm_campaign=web"


MONTHS_TR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
MONTHS_DE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
MONTHS_PT = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]

S = {
    "en": dict(
        locale="en_US", home="/", blog="/blog/", app=app_link('blog'), play=play_link("blog"), play_badge='Get it on Google Play', bar_t='Pipgrove', bar_s='Free for your first week', bar_get='Get', bar_x='Close', get="Get the app", blog_label="Blog",
        by="By the Pipgrove team.", read="min read", quick="Quick answers", more="Keep reading",
        cta_h="Beat cravings. <em>Grow a garden.</em>",
        cta_p="Pipgrove gives you an SOS for cravings, a garden that grows with every sugar-free day and a kind letter each morning. Try it free for 7 days.",
        tip_scan_h="See the hidden sugar before you buy",
        tip_scan_p="Scan a barcode in the store and Pipgrove shows the sugar in cubes, so you can see it before it goes in your cart.",
        tip_scan_a="Try the sugar scanner",
        tip_sos_h="Craving right now?",
        tip_sos_p="Open Pipgrove's 2-minute SOS. Breathe with Pip until the urge passes, no guilt and no calorie counting.",
        tip_sos_a="Try the 2-minute SOS",
        badge="Download on the App Store",
        foot="Pipgrove is a calm iPhone and Android coach for quitting added sugar. <a href=\"/\">See how it works</a>.",
        legal="Articles are for general information and are not medical advice. Apple and the App Store are trademarks of Apple Inc. Google Play is a trademark of Google LLC. © 2026 Pipgrove",
        other='<a href="/pt/" hreflang="pt" lang="pt">Português</a> · <a href="/tr/" hreflang="tr" lang="tr">Türkçe</a> · <a href="/de/" hreflang="de" lang="de">Deutsch</a> · <a href="/ja/" hreflang="ja" lang="ja">日本語</a>',
        idx_title="Quit Sugar Blog: Cravings, Withdrawal, Habits",
        idx_desc="Plain, research-backed guides to sugar cravings, sugar withdrawal and building a calmer relationship with sugar.",
        idx_h1="Notes from <em>the garden.</em>",
        idx_dek="Plain, research-backed guides to sugar cravings, withdrawal and habits that last. No diet culture, no shame.",
        idx_og="The Pipgrove blog",
    ),
    "pt": dict(
        locale="pt_BR", home="/pt/", blog="/pt/blog/", app=app_link('pt-blog'), play=play_link("pt-blog"), play_badge='Disponível no Google Play', bar_t='Pipgrove', bar_s='Grátis na primeira semana', bar_get='Baixar', bar_x='Fechar', get="Baixar o app", blog_label="Blog",
        by="Pela equipe Pipgrove.", read="min de leitura", quick="Respostas rápidas", more="Continue lendo",
        cta_h="Vença a vontade. <em>Cultive um jardim.</em>",
        cta_p="O Pipgrove tem um SOS para a vontade de doce, um jardim que cresce a cada dia sem açúcar e uma carta gentil toda manhã. Teste grátis por 7 dias.",
        tip_scan_h="Veja o açúcar escondido antes de comprar",
        tip_scan_p="Escaneie o código de barras no mercado e o Pipgrove mostra o açúcar em cubos antes de ir para o carrinho.",
        tip_scan_a="Testar o leitor de açúcar",
        tip_sos_h="Bateu a vontade de doce agora?",
        tip_sos_p="Abra o SOS de 2 minutos do Pipgrove. Respire com o Pip até a vontade passar, sem culpa e sem contar calorias.",
        tip_sos_a="Testar o SOS de 2 minutos",
        badge="Baixar na App Store",
        foot="Pipgrove é um coach calmo para iPhone e Android que ajuda a largar o açúcar adicionado. <a href=\"/pt/\">Veja como funciona</a>.",
        legal="Os artigos são informativos e não substituem orientação médica. Apple e App Store são marcas da Apple Inc. Google Play é uma marca da Google LLC. © 2026 Pipgrove",
        other='<a href="/" hreflang="en" lang="en">English</a> · <a href="/tr/" hreflang="tr" lang="tr">Türkçe</a> · <a href="/de/" hreflang="de" lang="de">Deutsch</a> · <a href="/ja/" hreflang="ja" lang="ja">日本語</a>',
        idx_title="Blog para largar o açúcar: vontade de doce e hábitos",
        idx_desc="Guias simples e baseados em pesquisa sobre vontade de comer doce, abstinência de açúcar e hábitos que duram.",
        idx_h1="Notas do <em>jardim.</em>",
        idx_dek="Guias simples sobre vontade de doce e hábitos que duram. Sem dieta da moda, sem culpa.",
        idx_og="O blog do Pipgrove",
    ),
    "tr": dict(
        locale="tr_TR", home="/tr/", blog="/tr/blog/", app=app_link('tr-blog'), play=play_link("tr-blog"), play_badge="Google Play'den indir", bar_t='Pipgrove', bar_s='İlk hafta ücretsiz', bar_get='İndir', bar_x='Kapat', get="Uygulamayı indir", blog_label="Blog",
        by="Pipgrove ekibi.", read="dk okuma", quick="Kısa cevaplar", more="Okumaya devam et",
        cta_h="Tatlı krizini yen. <em>Bir bahçe büyüt.</em>",
        cta_p="Pipgrove'da tatlı krizi için bir SOS düğmesi, şekersiz geçen her günle büyüyen bir bahçe ve her sabah nazik bir mektup var. 7 gün ücretsiz dene.",
        tip_scan_h="Gizli şekeri almadan önce gör",
        tip_scan_p="Markette ürünün barkodunu tara, Pipgrove şekeri küp olarak göstersin. Sepete girmeden önce gör.",
        tip_scan_a="Şeker tarayıcıyı dene",
        tip_sos_h="Tatlı krizi şu an mı geldi?",
        tip_sos_p="Pipgrove'un 2 dakikalık SOS'unu aç. Pip ile nefes al, istek geçene kadar bekle. Suçluluk yok, kalori sayma yok.",
        tip_sos_a="2 dakikalık SOS'u dene",
        badge="App Store'dan indir",
        foot="Pipgrove, eklenmiş şekeri bırakmana yardım eden sakin bir iPhone ve Android koçu. <a href=\"/tr/\">Nasıl çalıştığını gör</a>.",
        legal="Yazılar genel bilgi amaçlıdır, tıbbi tavsiye yerine geçmez. Apple ve App Store, Apple Inc.'in, Google Play ise Google LLC'nin ticari markalarıdır. © 2026 Pipgrove",
        other='<a href="/" hreflang="en" lang="en">English</a> · <a href="/pt/" hreflang="pt" lang="pt">Português</a> · <a href="/de/" hreflang="de" lang="de">Deutsch</a> · <a href="/ja/" hreflang="ja" lang="ja">日本語</a>',
        idx_title="Şekeri Bırakma Blogu: Tatlı Krizi ve Alışkanlıklar",
        idx_desc="Tatlı krizi, şekeri bırakma ve kalıcı alışkanlıklar hakkında sade, araştırmaya dayalı rehberler.",
        idx_h1="Bahçeden <em>notlar.</em>",
        idx_dek="Tatlı krizi ve şekeri bırakma üzerine sade rehberler. Diyet modası yok, suçluluk yok.",
        idx_og="Pipgrove blogu",
    ),
    "de": dict(
        locale="de_DE", home="/de/", blog="/de/blog/", app=app_link('de-blog'), play=play_link("de-blog"), play_badge='Jetzt bei Google Play', bar_t='Pipgrove', bar_s='Die erste Woche gratis', bar_get='Laden', bar_x='Schließen', get="App laden", blog_label="Blog",
        by="Vom Pipgrove-Team.", read="Min. Lesezeit", quick="Kurz beantwortet", more="Weiterlesen",
        cta_h="Heißhunger besiegen. <em>Einen Garten wachsen lassen.</em>",
        cta_p="Pipgrove gibt dir einen SOS-Knopf für Heißhunger, einen Garten, der mit jedem zuckerfreien Tag wächst, und jeden Morgen einen freundlichen Brief. 7 Tage kostenlos testen.",
        tip_scan_h="Versteckten Zucker vor dem Kauf sehen",
        tip_scan_p="Scanne im Supermarkt den Barcode, und Pipgrove zeigt dir den Zucker in Würfeln, bevor das Produkt im Einkaufswagen landet.",
        tip_scan_a="Zucker-Scanner ausprobieren",
        tip_sos_h="Gerade Heißhunger auf Süßes?",
        tip_sos_p="Öffne den 2-Minuten-SOS in Pipgrove. Atme mit Pip, bis der Drang vorbei ist, ohne schlechtes Gewissen und ohne Kalorienzählen.",
        tip_sos_a="2-Minuten-SOS ausprobieren",
        badge="Laden im App Store",
        foot="Pipgrove ist ein ruhiger Coach für iPhone und Android, der dir hilft, weniger zugesetzten Zucker zu essen. <a href=\"/de/\">So funktioniert es</a>.",
        legal="Die Artikel dienen der allgemeinen Information und ersetzen keine ärztliche Beratung. Apple und App Store sind Marken der Apple Inc. Google Play ist eine Marke der Google LLC. © 2026 Pipgrove",
        other='<a href="/" hreflang="en" lang="en">English</a> · <a href="/pt/" hreflang="pt" lang="pt">Português</a> · <a href="/tr/" hreflang="tr" lang="tr">Türkçe</a> · <a href="/ja/" hreflang="ja" lang="ja">日本語</a>',
        idx_title="Zuckerfrei-Blog: Heißhunger, Zuckerentzug, Gewohnheiten",
        idx_desc="Einfache, fundierte Ratgeber zu Heißhunger auf Süßes, Zucker im Alltag und Gewohnheiten, die bleiben.",
        idx_h1="Notizen aus <em>dem Garten.</em>",
        idx_dek="Einfache Ratgeber zu Heißhunger, Zucker im Alltag und Gewohnheiten, die bleiben. Keine Diätkultur, kein schlechtes Gewissen.",
        idx_og="Der Pipgrove-Blog",
    ),
    "ja": dict(
        locale="ja_JP", home="/ja/", blog="/ja/blog/", app=app_link('ja-blog'), play=play_link("ja-blog"), play_badge='Google Play で手に入れよう', bar_t='Pipgrove', bar_s='最初の1週間は無料', bar_get='入手', bar_x='閉じる', get="アプリを入手", blog_label="ブログ",
        by="Pipgrove編集部", read="分で読めます", quick="よくある質問", more="あわせて読みたい",
        cta_h="甘いものの欲求に勝つ。<em>庭を育てよう。</em>",
        cta_p="Pipgroveには、甘いものが欲しくなった瞬間のためのSOSボタン、砂糖を控えた日ごとに育つ庭、毎朝届くやさしい手紙があります。7日間無料で試せます。",
        tip_scan_h="買う前に、隠れた砂糖を見える化",
        tip_scan_p="お店で商品のバーコードをスキャンすると、Pipgroveが砂糖の量を角砂糖の数で表示します。カゴに入れる前に確認できます。",
        tip_scan_a="砂糖スキャナーを試す",
        tip_sos_h="今、甘いものが欲しい？",
        tip_sos_p="Pipgroveの2分間SOSを開いて、Pipと一緒に深呼吸。欲求の波が過ぎるまで寄り添います。罪悪感もカロリー計算もいりません。",
        tip_sos_a="2分間SOSを試す",
        badge="App Store からダウンロード",
        foot="Pipgroveは、加えられた砂糖を減らしたい人のための、やさしいiPhone・Android向けコーチアプリです。<a href=\"/ja/\">詳しく見る</a>",
        legal="記事は一般的な情報であり、医療上の助言ではありません。Apple、App StoreはApple Inc.の商標です。Google PlayはGoogle LLCの商標です。© 2026 Pipgrove",
        other='<a href="/" hreflang="en" lang="en">English</a> · <a href="/pt/" hreflang="pt" lang="pt">Português</a> · <a href="/tr/" hreflang="tr" lang="tr">Türkçe</a> · <a href="/de/" hreflang="de" lang="de">Deutsch</a>',
        idx_title="砂糖を控えるブログ：甘いものの欲求と習慣",
        idx_desc="甘いものがやめられない、砂糖の摂りすぎが気になる。そんな人のための、やさしく根拠のあるガイド。",
        idx_h1="庭から<em>のノート。</em>",
        idx_dek="甘いものの欲求、身近な飲み物や食品の砂糖、続く習慣づくりについてのやさしいガイド。極端なダイエットも罪悪感もなし。",
        idx_og="Pipgroveブログ",
    ),
}


def parse(path):
    raw = path.read_text(encoding="utf-8")
    head, body = raw.split("\n---\n", 1)
    meta, faq = {"lang": "en"}, []
    for line in head.strip().splitlines():
        k, v = line.split(":", 1)
        v = v.strip()
        if k == "faq":
            q, a = [x.strip() for x in v.split("|", 1)]
            faq.append((q, a))
        else:
            meta[k.strip()] = v
    meta["faq"] = faq
    md = markdown.Markdown(extensions=["tables", "toc", "attr_list", "md_in_html"])
    meta["html"] = md.convert(body)
    meta["words"] = len(re.findall(r"\w+", re.sub(r"<[^>]+>", " ", body)))
    meta["path"] = f"{S[meta['lang']]['blog']}{meta['slug']}/"
    return meta


HEAD = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#070b16">
<meta name="apple-itunes-app" content="app-id=6831633288">
<meta property="og:type" content="{ogtype}">
<meta property="og:locale" content="{locale}">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/icon.png">
<link rel="preload" href="/assets/fonts/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/manrope-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/blog.css">
<script src="/assets/ga.js" async></script>
{extra}{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <a class="brand" href="{home}"><img src="/assets/icon.png" alt="" width="30" height="30"><span>Pipgrove</span></a>
  <nav aria-label="Main"><a href="{blog}">{blog_label}</a><a class="get" href="{app}" data-play="{play}">{get}</a></nav>
</header>
"""

FOOT = """<footer class="foot">
  <div class="inner">
    <p>{foot}</p>
    <nav aria-label="Pipgrove links"><a href="{blog}">Blog</a><a href="https://www.instagram.com/pipgrove" rel="me noopener">Instagram</a><a href="https://www.tiktok.com/@pipgrove" rel="me noopener">TikTok</a><a href="/support.html">Support</a><a href="/privacy.html">Privacy</a><a href="/health.html">Health note</a><span class="lang-switch">{other}</span></nav>
    <p class="legal">{legal}</p>
  </div>
</footer>
</body>
</html>
"""


def nice_date(d, lang):
    y, m, dd = map(int, d.split("-"))
    if lang == "pt":
        return f"{dd} de {MONTHS_PT[m - 1]} de {y}"
    if lang == "tr":
        return f"{dd} {MONTHS_TR[m - 1]} {y}"
    if lang == "de":
        return f"{dd}. {MONTHS_DE[m - 1]} {y}"
    if lang == "ja":
        return f"{y}年{m}月{dd}日"
    return date(y, m, dd).strftime("%B %-d, %Y")


def head(s, lang, **kw):
    return HEAD.format(lang=lang, locale=s["locale"], home=s["home"], blog=s["blog"], blog_label=s["blog_label"],
                       app=s["app"], play=s["play"], get=s["get"], SITE=SITE, **kw)


def foot(s):
    return FOOT.format(foot=s["foot"], blog=s["blog"], other=s["other"], legal=s["legal"])


def post_page(p, others):
    s, lang = S[p["lang"]], p["lang"]
    url = SITE + p["path"]
    modified = p.get("updated", p["date"])
    article = {
        "@context": "https://schema.org", "@type": "BlogPosting", "inLanguage": lang,
        "headline": p["title"], "description": p["description"],
        "datePublished": p["date"], "dateModified": modified,
        "author": {"@type": "Organization", "name": "Pipgrove", "url": SITE + "/"},
        "publisher": {"@type": "Organization", "name": "Pipgrove", "logo": {"@type": "ImageObject", "url": SITE + "/assets/icon.png"}},
        "image": SITE + p["image"], "mainEntityOfPage": url, "wordCount": p["words"],
    }
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Pipgrove", "item": SITE + s["home"]},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + s["blog"]},
        {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]}
    lds = [article, crumbs]
    if p["faq"]:
        lds.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    extra = '<script src="/assets/tools.js" defer></script>\n' if 'data-tool=' in p["html"] else ""
    faq_html = ""
    if p["faq"]:
        faq_html = f'<section class="post-faq" aria-labelledby="faq-h"><h2 id="faq-h">{s["quick"]}</h2>' + "".join(
            f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in p["faq"]) + "</section>"
    if "[[scan]]" not in p["html"] and "[[sos]]" not in p["html"]:
        # Every post gets one mid-article app box: sugar-in-X posts get the scanner, the rest the SOS
        kind = "scan" if re.search(r"sugar-in|seker-var|tem-acucar|acucar-escondido|kolada|leite|zucker-in|wie-viel-zucker|satou", p["slug"]) else "sos"
        hs = [m.start() for m in re.finditer(r"<h2[ >]", p["html"])]
        if len(hs) >= 2:
            p["html"] = p["html"][:hs[1]] + f"<p>[[{kind}]]</p>\n" + p["html"][hs[1]:]
    for kind, img in (("scan", "pip_encourage"), ("sos", "pip_calm")):
        tip = (f'<aside class="tip" aria-label="Pipgrove"><img src="/assets/art/{img}.webp" alt="" width="64" height="64" loading="lazy" decoding="async">'
               f'<div><p class="tip-h">{s["tip_" + kind + "_h"]}</p><p>{s["tip_" + kind + "_p"]}</p>'
               f'<a href="{s["app"].replace("ct=", "ct=" + kind + "-")}" data-play="{s["play"].replace("utm_medium=", "utm_medium=" + kind + "-")}" data-loc="tip-{kind}">{s["tip_" + kind + "_a"]} &rarr;</a></div></aside>')
        p["html"] = re.sub(rf"<p>\[\[{kind}\]\]</p>", lambda m: tip, p["html"])
    more = "".join(f'<li><a href="{o["path"]}">{html.escape(o["title"])}</a></li>' for o in others[:6])
    minutes = max(1, round(p["words"] / 230)) if lang != "ja" else max(1, round(len(re.sub(r"<[^>]+>|\s", "", p["html"])) / 500))
    when = f'<time datetime="{p['date']}">{nice_date(p['date'], lang)}</time>'
    meta_line = f"{s['by']}・{when}・{minutes}{s['read']}" if lang == "ja" else f"{s['by']} {when}, {minutes} {s['read']}."
    out = head(s, lang, title=html.escape(p.get("seotitle", p["title"])), description=html.escape(p["description"]), url=url,
               ogtype="article", ogtitle=html.escape(p["title"]), ld=ld, extra=extra)
    out += f"""<main id="main" class="post">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{s['home']}">Pipgrove</a> / <a href="{s['blog']}">Blog</a></nav>
  <header class="post-head">
    <h1>{html.escape(p['title'])}</h1>
    <p class="dek">{html.escape(p['description'])}</p>
    <p class="meta">{meta_line}</p>
  </header>
  <article class="prose">
{p['html']}
  </article>
  {faq_html}
  <aside class="cta" aria-label="Pipgrove">
    <img src="/assets/art/pip_cheer.webp" alt="" width="120" height="120" loading="lazy" decoding="async">
    <div><p class="cta-h">{s['cta_h']}</p><p>{s['cta_p']}</p>
    <div class="badges"><a class="badge" href="{s['app']}">{s['badge']}</a><a class="badge play" href="{s['play']}">{s['play_badge']}</a></div></div>
  </aside>
  <section class="more" aria-labelledby="more-h"><h2 id="more-h">{s['more']}</h2><ul>{more}</ul></section>
</main>
<div class="appbar" data-appbar hidden><a href="{s['app']}" data-play="{s['play']}" data-loc="appbar"><img src="/assets/icon.png" alt="" width="36" height="36"><span><b>{s['bar_t']}</b><small>{s['bar_s']}</small></span><em>{s['bar_get']}</em></a><button type="button" aria-label="{s['bar_x']}">&times;</button></div>
"""
    return out + foot(s)


def index_page(posts, lang):
    s = S[lang]
    url = SITE + s["blog"]
    ld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Blog", "name": s["idx_og"], "url": url, "inLanguage": lang,
        "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": SITE + p["path"], "datePublished": p["date"]} for p in posts]},
        ensure_ascii=False) + "</script>"
    out = head(s, lang, title=s["idx_title"], description=s["idx_desc"], url=url, ogtype="website", ogtitle=s["idx_og"], ld=ld, extra="")
    cards = "".join(f"""<li class="card"><a href="{p['path']}"><img src="{p['image']}" alt="" width="96" height="96" loading="lazy" decoding="async"><span><b>{html.escape(p['title'])}</b><small>{html.escape(p['description'])}</small></span></a></li>""" for p in posts)
    out += f"""<main id="main" class="blog-index">
  <header class="post-head"><h1>{s['idx_h1']}</h1><p class="dek">{s['idx_dek']}</p></header>
  <ul class="cards">{cards}</ul>
</main>
"""
    return out + foot(s)


def main():
    posts = sorted((parse(f) for f in (ROOT / "content/blog").glob("*.md")), key=lambda p: p["date"], reverse=True)
    for lang in S:
        mine = [p for p in posts if p["lang"] == lang]
        for p in mine:
            d = ROOT / p["path"].strip("/")
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(post_page(p, [o for o in mine if o is not p]), encoding="utf-8")
        if mine:
            d = ROOT / S[lang]["blog"].strip("/")
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(index_page(mine, lang), encoding="utf-8")
    today = date.today().isoformat()
    # Home pages are translations of each other, so they carry hreflang alternates.
    alt = ('<xhtml:link rel="alternate" hreflang="en" href="https://pipgrove.com/"/>'
           '<xhtml:link rel="alternate" hreflang="pt" href="https://pipgrove.com/pt/"/>'
           '<xhtml:link rel="alternate" hreflang="tr" href="https://pipgrove.com/tr/"/>'
           '<xhtml:link rel="alternate" hreflang="de" href="https://pipgrove.com/de/"/>'
           '<xhtml:link rel="alternate" hreflang="ja" href="https://pipgrove.com/ja/"/>'
           '<xhtml:link rel="alternate" hreflang="x-default" href="https://pipgrove.com/"/>')
    urls = [("/", today, "1.0", alt), ("/pt/", today, "0.9", alt), ("/tr/", today, "0.9", alt), ("/de/", today, "0.9", alt), ("/ja/", today, "0.9", alt)]
    for lang in S:
        mine = [p for p in posts if p["lang"] == lang]
        if mine:
            urls.append((S[lang]["blog"], today, "0.8", ""))
            urls += [(p["path"], p.get("updated", p["date"]), "0.7", "") for p in mine]
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n') + "".join(
        f"  <url><loc>{SITE}{u}</loc><lastmod>{m}</lastmod><priority>{pr}</priority>{a}</url>\n" for u, m, pr, a in urls) + "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")
    print(f"built {len(posts)} posts")


if __name__ == "__main__":
    main()
