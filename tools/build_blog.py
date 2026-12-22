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
        by='By <a href="/about/" rel="author">Berkay Tuğrul</a>, Pipgrove founder.', read="min read", quick="Quick answers", more="Keep reading",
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
        upd='Updated',
        src_h='Sources',
        src_p='Numbers in this article come from these sources. We re-check them when labels or guidance change.',
        about='About',
        ab_title='About Pipgrove: Who Writes This and How We Check It',
        ab_desc='Who is behind Pipgrove, how we write and fact-check our sugar guides, which sources we use and how to reach us.',
        ab_h1='About Pipgrove <em>and how we write.</em>',
        ab_body='<p>Pipgrove is a small, independent iPhone and Android app that helps people eat less added sugar without diet culture or shame. It is built and run by <strong>Berkay Tuğrul</strong>, an independent app developer based in Antalya, Türkiye. The blog exists for the same reason as the app: to make sugar easy to see and cravings easier to ride out.</p>\n<h2 id="berkay">Who writes the articles</h2>\n<p>Articles are written and edited by Berkay Tuğrul, Pipgrove\'s founder. Berkay is not a doctor or dietitian, so the articles do not give personal medical or diet advice. They explain public, checkable facts (how much sugar is in a drink, what health bodies recommend) and practical habit ideas. Learn more about Berkay\'s work at <a href="https://berkaytugrul.com/" rel="me">berkaytugrul.com</a>.</p>\n<h2 id="sources">How we check facts</h2>\n<ul>\n<li><strong>Sugar amounts</strong> come from manufacturers\' own nutrition labels and from <a href="https://fdc.nal.usda.gov/">USDA FoodData Central</a>. We name the serving size, because the same drink can differ by country and pack size.</li>\n<li><strong>Daily limits</strong> come from the <a href="https://www.who.int/publications/i/item/9789241549028">World Health Organization</a> and the <a href="https://www.heart.org/en/healthy-living/healthy-eating/eat-smart/sugar/added-sugars">American Heart Association</a>, and for other countries from their national health bodies.</li>\n<li><strong>Health effects</strong> are only described when a health body or a peer-reviewed review supports them. We link the source next to the claim and list every source at the end of each article.</li>\n<li>Each article shows when it was published and when it was last updated. When a label, a guideline or a reader\'s correction changes a number, we update the article.</li>\n</ul>\n<h2 id="not-advice">What Pipgrove is not</h2>\n<p>Pipgrove is a habit coach, not a medical device. If you have diabetes, are pregnant, take medication that affects blood sugar or have a history of disordered eating, talk to a doctor before changing how you eat. See our <a href="/health.html">health note</a>.</p>\n<h2 id="contact">Corrections and contact</h2>\n<p>Found a wrong number or an outdated label? Email <a href="mailto:hello@pipgrove.com">hello@pipgrove.com</a> and we will check it and fix the article.</p>',
    ),
    "pt": dict(
        locale="pt_BR", home="/pt/", blog="/pt/blog/", app=app_link('pt-blog'), play=play_link("pt-blog"), play_badge='Disponível no Google Play', bar_t='Pipgrove', bar_s='Grátis na primeira semana', bar_get='Baixar', bar_x='Fechar', get="Baixar o app", blog_label="Blog",
        by='Por <a href="/pt/about/" rel="author">Berkay Tuğrul</a>, fundador do Pipgrove.', read="min de leitura", quick="Respostas rápidas", more="Continue lendo",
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
        upd='Atualizado em',
        src_h='Fontes',
        src_p='Os números deste artigo vêm destas fontes. Revisamos quando rótulos ou recomendações mudam.',
        about='Sobre',
        ab_title='Sobre o Pipgrove: quem escreve e como checamos',
        ab_desc='Quem está por trás do Pipgrove, como escrevemos e checamos nossos guias sobre açúcar e quais fontes usamos.',
        ab_h1='Sobre o Pipgrove <em>e como escrevemos.</em>',
        ab_body='<p>O Pipgrove é um app independente para iPhone e Android que ajuda a comer menos açúcar adicionado, sem dieta da moda e sem culpa. Ele é criado e mantido por <strong>Berkay Tuğrul</strong>, desenvolvedor independente de apps em Antalya, Turquia.</p>\n<h2 id="berkay">Quem escreve os artigos</h2>\n<p>Os artigos são escritos e editados por Berkay Tuğrul, fundador do Pipgrove. Berkay não é médico nem nutricionista, por isso os artigos não dão orientação médica ou nutricional individual. Eles explicam fatos públicos e verificáveis (quanto açúcar tem um alimento, o que órgãos de saúde recomendam) e ideias práticas de hábito. Saiba mais em <a href="https://berkaytugrul.com/pt/" rel="me">berkaytugrul.com</a>.</p>\n<h2 id="sources">Como checamos os fatos</h2>\n<ul>\n<li><strong>Quantidade de açúcar:</strong> rótulos nutricionais dos fabricantes e tabelas oficiais como a <a href="https://www.tbca.net.br/">TBCA</a>, sempre com a porção indicada.</li>\n<li><strong>Limites diários:</strong> <a href="https://www.who.int/publications/i/item/9789241549028">Organização Mundial da Saúde</a> e o <a href="https://www.gov.br/saude/pt-br/assuntos/saude-brasil/publicacoes-para-promocao-a-saude/guia_alimentar_populacao_brasileira_2ed.pdf/view">Guia Alimentar do Ministério da Saúde</a>.</li>\n<li><strong>Efeitos na saúde:</strong> só quando um órgão de saúde ou uma revisão científica sustenta. A fonte fica ao lado da afirmação e todas aparecem no fim do artigo.</li>\n<li>Cada artigo mostra a data de publicação e da última atualização.</li>\n</ul>\n<h2 id="not-advice">O que o Pipgrove não é</h2>\n<p>O Pipgrove é um coach de hábitos, não um dispositivo médico. Se você tem diabetes, está grávida, usa remédios que afetam a glicemia ou tem histórico de transtorno alimentar, fale com um médico antes de mudar a alimentação.</p>\n<h2 id="contact">Correções e contato</h2>\n<p>Achou um número errado? Escreva para <a href="mailto:hello@pipgrove.com">hello@pipgrove.com</a> e corrigimos o artigo.</p>',
    ),
    "tr": dict(
        locale="tr_TR", home="/tr/", blog="/tr/blog/", app=app_link('tr-blog'), play=play_link("tr-blog"), play_badge="Google Play'den indir", bar_t='Pipgrove', bar_s='İlk hafta ücretsiz', bar_get='İndir', bar_x='Kapat', get="Uygulamayı indir", blog_label="Blog",
        by='Yazan: <a href="/tr/about/" rel="author">Berkay Tuğrul</a>, Pipgrove kurucusu.', read="dk okuma", quick="Kısa cevaplar", more="Okumaya devam et",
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
        upd='Güncelleme',
        src_h='Kaynaklar',
        src_p='Bu yazıdaki rakamlar şu kaynaklardan geliyor. Etiketler ya da öneriler değişince yeniden kontrol ediyoruz.',
        about='Hakkımızda',
        ab_title='Pipgrove Hakkında: Kim Yazıyor, Nasıl Kontrol Ediyoruz',
        ab_desc="Pipgrove'un arkasında kim var, şeker rehberlerini nasıl yazıp kontrol ediyoruz ve hangi kaynakları kullanıyoruz.",
        ab_h1='Pipgrove hakkında <em>ve nasıl yazıyoruz.</em>',
        ab_body='<p>Pipgrove, eklenmiş şekeri diyet baskısı ve suçluluk olmadan azaltmana yardım eden bağımsız bir iPhone ve Android uygulaması. Uygulamayı Antalya\'da bağımsız uygulama geliştiricisi <strong>Berkay Tuğrul</strong> geliştiriyor ve yönetiyor.</p>\n<h2 id="berkay">Yazıları kim yazıyor</h2>\n<p>Yazıları Pipgrove\'un kurucusu Berkay Tuğrul yazıyor ve düzenliyor. Berkay doktor ya da diyetisyen değil; bu yüzden yazılar kişiye özel tıbbi veya beslenme tavsiyesi vermez. Herkesin kontrol edebileceği bilgileri (bir üründe ne kadar şeker var, sağlık kuruluşları ne öneriyor) ve pratik alışkanlık fikirlerini anlatır. Berkay\'ın diğer işleri: <a href="https://berkaytugrul.com/tr/" rel="me">berkaytugrul.com</a>.</p>\n<h2 id="sources">Bilgileri nasıl kontrol ediyoruz</h2>\n<ul>\n<li><strong>Şeker miktarları:</strong> üreticinin besin etiketi ve <a href="https://turkomp.tarimorman.gov.tr/">TürKomp</a> gibi resmi besin veri tabanları; porsiyonu her zaman yazıyoruz.</li>\n<li><strong>Günlük sınırlar:</strong> <a href="https://www.who.int/publications/i/item/9789241549028">Dünya Sağlık Örgütü</a> ve <a href="https://hsgm.saglik.gov.tr/tr/beslenmehareket-haberler/turkiye-beslenme-rehberi-tuber-2022.html">Türkiye Beslenme Rehberi (TÜBER)</a>.</li>\n<li><strong>Sağlık etkileri:</strong> yalnızca bir sağlık kuruluşu ya da bilimsel derleme destekliyorsa yazıyoruz. Kaynak iddianın yanında, tüm kaynaklar yazının sonunda.</li>\n<li>Her yazıda yayın ve son güncelleme tarihi var.</li>\n</ul>\n<h2 id="not-advice">Pipgrove ne değildir</h2>\n<p>Pipgrove bir alışkanlık koçu, tıbbi cihaz değil. Diyabetin varsa, hamileysen, kan şekerini etkileyen ilaç kullanıyorsan ya da yeme bozukluğu geçmişin varsa beslenmeni değiştirmeden önce doktoruna danış.</p>\n<h2 id="contact">Düzeltme ve iletişim</h2>\n<p>Yanlış bir rakam mı gördün? <a href="mailto:hello@pipgrove.com">hello@pipgrove.com</a> adresine yaz, kontrol edip yazıyı düzeltelim.</p>',
    ),
    "de": dict(
        locale="de_DE", home="/de/", blog="/de/blog/", app=app_link('de-blog'), play=play_link("de-blog"), play_badge='Jetzt bei Google Play', bar_t='Pipgrove', bar_s='Die erste Woche gratis', bar_get='Laden', bar_x='Schließen', get="App laden", blog_label="Blog",
        by='Von <a href="/de/about/" rel="author">Berkay Tuğrul</a>, Gründer von Pipgrove.', read="Min. Lesezeit", quick="Kurz beantwortet", more="Weiterlesen",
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
        upd='Aktualisiert am',
        src_h='Quellen',
        src_p='Die Zahlen in diesem Artikel stammen aus diesen Quellen. Wir prüfen sie erneut, wenn sich Etiketten oder Empfehlungen ändern.',
        about='Über uns',
        ab_title='Über Pipgrove: Wer schreibt und wie wir prüfen',
        ab_desc='Wer hinter Pipgrove steht, wie wir unsere Zucker-Ratgeber schreiben und prüfen und welche Quellen wir nutzen.',
        ab_h1='Über Pipgrove <em>und wie wir schreiben.</em>',
        ab_body='<p>Pipgrove ist eine unabhängige iPhone- und Android-App, die hilft, weniger zugesetzten Zucker zu essen, ohne Diätkultur und ohne schlechtes Gewissen. Entwickelt und betrieben wird sie von <strong>Berkay Tuğrul</strong>, einem unabhängigen App-Entwickler aus Antalya, Türkei.</p>\n<h2 id="berkay">Wer die Artikel schreibt</h2>\n<p>Die Artikel schreibt und redigiert Berkay Tuğrul, der Gründer von Pipgrove. Berkay ist weder Arzt noch Ernährungsberater, deshalb geben die Artikel keine persönliche medizinische oder Ernährungsberatung. Sie erklären öffentliche, überprüfbare Fakten (wie viel Zucker ein Produkt enthält, was Gesundheitsorganisationen empfehlen) und praktische Ideen für Gewohnheiten. Mehr über Berkay: <a href="https://berkaytugrul.com/de/" rel="me">berkaytugrul.com</a>.</p>\n<h2 id="sources">Wie wir Fakten prüfen</h2>\n<ul>\n<li><strong>Zuckermengen:</strong> Nährwertangaben der Hersteller und offizielle Datenbanken wie der <a href="https://www.blsdb.de/">Bundeslebensmittelschlüssel</a>, immer mit Portionsgröße.</li>\n<li><strong>Tageshöchstmengen:</strong> <a href="https://www.who.int/publications/i/item/9789241549028">Weltgesundheitsorganisation</a> und <a href="https://www.dge.de/">Deutsche Gesellschaft für Ernährung</a>.</li>\n<li><strong>Gesundheitliche Wirkungen</strong> nennen wir nur, wenn eine Gesundheitsorganisation oder eine wissenschaftliche Übersichtsarbeit sie stützt. Die Quelle steht neben der Aussage, alle Quellen am Ende des Artikels.</li>\n<li>Jeder Artikel zeigt Veröffentlichungs- und Aktualisierungsdatum.</li>\n</ul>\n<h2 id="not-advice">Was Pipgrove nicht ist</h2>\n<p>Pipgrove ist ein Gewohnheits-Coach, kein Medizinprodukt. Wenn du Diabetes hast, schwanger bist, Medikamente nimmst, die den Blutzucker beeinflussen, oder eine Essstörung hattest, sprich vor einer Ernährungsumstellung mit deiner Ärztin oder deinem Arzt.</p>\n<h2 id="contact">Korrekturen und Kontakt</h2>\n<p>Eine Zahl ist falsch oder veraltet? Schreib an <a href="mailto:hello@pipgrove.com">hello@pipgrove.com</a>, wir prüfen und korrigieren den Artikel.</p>',
    ),
    "ja": dict(
        locale="ja_JP", home="/ja/", blog="/ja/blog/", app=app_link('ja-blog'), play=play_link("ja-blog"), play_badge='Google Play で手に入れよう', bar_t='Pipgrove', bar_s='最初の1週間は無料', bar_get='入手', bar_x='閉じる', get="アプリを入手", blog_label="ブログ",
        by='執筆：<a href="/ja/about/" rel="author">Berkay Tuğrul</a>（Pipgrove創業者）', read="分で読めます", quick="よくある質問", more="あわせて読みたい",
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
        upd='更新日',
        src_h='出典',
        src_p='この記事の数値は以下の出典にもとづいています。表示や指針が変わったときは見直します。',
        about='運営者情報',
        ab_title='Pipgroveについて：執筆者と情報の確認方法',
        ab_desc='Pipgroveの運営者、砂糖に関する記事の書き方と確認方法、使っている出典について。',
        ab_h1='Pipgroveについて<em>と記事の書き方。</em>',
        ab_body='<p>Pipgroveは、極端なダイエットや罪悪感なしに、加えられた砂糖を減らすためのiPhone・Android向けの独立系アプリです。トルコ・アンタルヤの独立系アプリ開発者 <strong>Berkay Tuğrul</strong> が開発・運営しています。</p>\n<h2 id="berkay">記事の執筆者</h2>\n<p>記事はPipgrove創業者のBerkay Tuğrulが執筆・編集しています。Berkayは医師や管理栄養士ではないため、記事は個別の医療・栄養指導を行いません。誰でも確認できる事実（食品や飲み物の砂糖の量、公的機関の推奨）と、実践しやすい習慣のアイデアを紹介します。詳しくは <a href="https://berkaytugrul.com/ja/" rel="me">berkaytugrul.com</a>。</p>\n<h2 id="sources">情報の確認方法</h2>\n<ul>\n<li><strong>砂糖の量</strong>：メーカーの栄養成分表示と、<a href="https://fooddb.mext.go.jp/">日本食品標準成分表</a>などの公的データベース。必ず容量を明記します。</li>\n<li><strong>1日の目安</strong>：<a href="https://www.who.int/publications/i/item/9789241549028">世界保健機関（WHO）</a>のガイドラインなど公的機関の情報。</li>\n<li><strong>健康への影響</strong>は、公的機関や学術レビューが裏づける場合のみ記載し、出典を本文と記事末にまとめます。</li>\n<li>各記事に公開日と最終更新日を表示しています。</li>\n</ul>\n<h2 id="not-advice">Pipgroveではないもの</h2>\n<p>Pipgroveは習慣づくりのコーチであり、医療機器ではありません。糖尿病の方、妊娠中の方、血糖に影響する薬を使っている方、摂食障害の経験がある方は、食事を変える前に医師に相談してください。</p>\n<h2 id="contact">訂正とお問い合わせ</h2>\n<p>数値の誤りや古い情報を見つけたら <a href="mailto:hello@pipgrove.com">hello@pipgrove.com</a> までご連絡ください。確認して記事を修正します。</p>',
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
    <nav aria-label="Pipgrove links"><a href="{blog}">Blog</a><a href="{about_url}">{about}</a><a href="https://www.instagram.com/pipgrove" rel="me noopener">Instagram</a><a href="https://www.tiktok.com/@pipgrove" rel="me noopener">TikTok</a>{legal_links}<span class="lang-switch">{other}</span></nav>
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
    return f"{date(y, m, dd).strftime('%B')} {dd}, {y}"


APPLE_SVG = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg>'
PLAY_SVG = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M22.018 13.298l-3.919 2.218-3.515-3.493 3.543-3.521 3.891 2.202a1.49 1.49 0 0 1 0 2.594zM1.337.924a1.486 1.486 0 0 0-.112.568v21.017c0 .217.045.419.124.6l11.155-11.087L1.337.924zm12.207 10.065l3.258-3.238L3.45.195a1.466 1.466 0 0 0-.946-.179l11.04 10.973zm0 2.067l-11 10.933c.298.036.612-.016.906-.183l13.324-7.54-3.23-3.21z"/></svg>'

# UX strings: table of contents on long posts, topic filters and app card on the blog index
UX = {
    "en": dict(toc="In this article", all="All", drinks="Drinks", foods="Foods", habits="Habits & basics", topics="Topics", tool_a="See your own drink: scan it in Pipgrove",
               idx_app_h="Craving right now?", idx_app_p="Pipgrove's SOS walks you through a craving in 2 minutes. SOS is always free."),
    "pt": dict(toc="Neste artigo", all="Todos", drinks="Bebidas", foods="Alimentos", habits="Hábitos e básico", topics="Temas", tool_a="Veja a sua bebida: escaneie no Pipgrove",
               idx_app_h="Bateu a vontade de doce?", idx_app_p="O SOS do Pipgrove te acompanha na vontade em 2 minutos. O SOS é sempre grátis."),
    "tr": dict(toc="Bu yazıda", all="Tümü", drinks="İçecekler", foods="Yiyecekler", habits="Alışkanlık ve temel", topics="Konular", tool_a="Kendi içeceğine bak: Pipgrove ile tara",
               idx_app_h="Tatlı krizi mi geldi?", idx_app_p="Pipgrove'un SOS'u krizi 2 dakikada atlatmana yardım eder. SOS her zaman ücretsiz."),
    "de": dict(toc="In diesem Artikel", all="Alle", drinks="Getränke", foods="Lebensmittel", habits="Gewohnheiten & Basics", topics="Themen", tool_a="Dein eigenes Getränk: in Pipgrove scannen",
               idx_app_h="Gerade Heißhunger?", idx_app_p="Der SOS in Pipgrove begleitet dich in 2 Minuten durch den Heißhunger. SOS ist immer kostenlos."),
    "ja": dict(toc="目次", all="すべて", drinks="飲み物", foods="食べ物", habits="習慣と基本", topics="トピック", tool_a="自分の飲み物をPipgroveでスキャン",
               idx_app_h="今、甘いものが欲しい？", idx_app_p="PipgroveのSOSが2分間、欲求の波に寄り添います。SOSはいつでも無料。"),
}
CATS = (  # first match wins; anything else counts as habits & basics
    ("drinks", r"coke|pepsi|sprite|dr-pepper|mountain-dew|red-bull|monster|gatorade|juice|beer|wine|milk|cerveja|suco|leite|refrigerante|cafe-sem|kolada|sutte|sekersiz-cay|cola"),
    ("foods", r"apple|ketchup|yogurt|breakfast|honey|brown-sugar|fruit|what-to-eat|pao-|tapioca|iogurte|frutas|mel-e|mascavo|sobremesa|ekmek|muzda|bitter|hurma|pekmez|balda|esmer|yogurtta|atistirmalik|sekersiz-tatli"),
)


def category(slug):
    return next((c for c, rx in CATS if re.search(rx, slug)), "habits")


def toc_html(page_html, words, lang):
    """Collapsible table of contents for long posts (5+ sections)."""
    hs = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', page_html)
    long_enough = words >= 900 if lang != "ja" else len(re.sub(r"<[^>]+>|\s", "", page_html)) >= 2500
    if len(hs) < 5 or not long_enough:
        return ""
    items = "".join(f'<li><a href="#{i}">{re.sub(r"<[^>]+>", "", t)}</a></li>' for i, t in hs)
    return f'<details class="toc"><summary>{UX[lang]["toc"]}</summary><ol>{items}</ol></details>'


AUTHOR = {"@type": "Person", "name": "Berkay Tuğrul", "alternateName": "Berkay Tugrul", "jobTitle": "Founder of Pipgrove",
          "sameAs": ["https://berkaytugrul.com/"]}
ABOUT = {"en": "/about/", "pt": "/pt/about/", "tr": "/tr/about/", "de": "/de/about/", "ja": "/ja/about/"}
SKIP_SRC = ("pipgrove.com", "apps.apple.com", "play.google.com")


def sources(page_html):
    """External links cited in the article, in order, without duplicates."""
    seen, out = set(), []
    for href, text in re.findall(r'<a href="(https?://[^"]+)"[^>]*>(.*?)</a>', page_html):
        if any(x in href for x in SKIP_SRC) or href in seen:
            continue
        seen.add(href)
        out.append((href, re.sub(r"<[^>]+>", "", text)))
    return out


def head(s, lang, **kw):
    return HEAD.format(lang=lang, locale=s["locale"], home=s["home"], blog=s["blog"], blog_label=s["blog_label"],
                       app=s["app"], play=s["play"], get=s["get"], SITE=SITE, **kw)


FOOT_LINKS = {"en": ("Support", "Privacy", "Health note"), "pt": ("Suporte", "Privacidade", "Nota de saúde"), "tr": ("Destek", "Gizlilik", "Sağlık notu"),
              "de": ("Hilfe", "Datenschutz", "Gesundheitshinweis"), "ja": ("サポート", "プライバシー", "健康に関する注意")}


def foot(s):
    lang = next(k for k, v in S.items() if v is s)
    pre = "" if lang == "en" else "/" + lang
    sup, priv, hea = FOOT_LINKS[lang]
    links = f'<a href="{pre}/support.html">{sup}</a><a href="{pre}/privacy.html">{priv}</a><a href="/health.html">{hea}</a>'
    return FOOT.format(legal_links=links, foot=s["foot"], blog=s["blog"], other=s["other"], legal=s["legal"], about=s["about"], about_url=ABOUT[lang])


ORG_ID = SITE + "/#org"
PERSON_ID = SITE + "/about/#berkay"


def alt_links(paths):
    """hreflang <link> tags for pages that are translations of each other (about, blog index)."""
    out = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">\n' for l, p in paths.items())
    return out + f'<link rel="alternate" hreflang="x-default" href="{SITE}{paths["en"]}">\n'


def alt_xml(paths):
    out = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{p}"/>' for l, p in paths.items())
    return out + f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{paths["en"]}"/>'


def about_page(lang):
    s = S[lang]
    url = SITE + ABOUT[lang]
    ld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "AboutPage", "url": url, "inLanguage": lang, "name": s["ab_title"],
        "mainEntity": {"@type": "Organization", "@id": ORG_ID, "name": "Pipgrove", "url": SITE + "/", "logo": SITE + "/assets/icon.png",
                       "email": "hello@pipgrove.com", "founder": AUTHOR | {"@id": PERSON_ID},
                       "sameAs": ["https://apps.apple.com/app/id6831633288", "https://play.google.com/store/apps/details?id=com.berkaytugrul.pipgrove",
                                  "https://www.instagram.com/pipgrove", "https://www.tiktok.com/@pipgrove"]}},
        ensure_ascii=False) + "</script>"
    out = head(s, lang, title=s["ab_title"], description=s["ab_desc"], url=url, ogtype="website", ogtitle=s["ab_title"], ld=ld, extra=alt_links(ABOUT))
    out += f"""<main id="main" class="post">
  <header class="post-head"><h1>{s['ab_h1']}</h1><p class="dek">{s['ab_desc']}</p></header>
  <article class="prose">
{s['ab_body']}
  </article>
</main>
"""
    return out + foot(s)


def post_page(p, others):
    s, lang = S[p["lang"]], p["lang"]
    url = SITE + p["path"]
    modified = p.get("updated", p["date"])
    article = {
        "@context": "https://schema.org", "@type": "BlogPosting", "inLanguage": lang,
        "headline": p["title"], "description": p["description"],
        "datePublished": p["date"], "dateModified": modified,
        "author": AUTHOR | {"@id": PERSON_ID, "url": SITE + ABOUT[lang] + "#berkay"},
        "publisher": {"@type": "Organization", "@id": ORG_ID, "name": "Pipgrove", "logo": {"@type": "ImageObject", "url": SITE + "/assets/icon.png"}},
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
    tool_link = (f'<p class="tool-cta"><a href="{s["app"].replace("ct=", "ct=tool-")}" data-play="{s["play"].replace("utm_medium=", "utm_medium=tool-")}" '
                 f'data-loc="tool">{UX[lang]["tool_a"]} &rarr;</a></p>')
    p["html"] = re.sub(r'(<div class="tool" data-tool="drink-cubes"[^>]*></div>)', lambda m: m.group(1) + tool_link, p["html"], count=1)
    more = "".join(f'<li><a href="{o["path"]}">{html.escape(o["title"])}</a></li>' for o in others[:6])
    minutes = max(1, round(p["words"] / 230)) if lang != "ja" else max(1, round(len(re.sub(r"<[^>]+>|\s", "", p["html"])) / 500))
    when = f'<time datetime="{p['date']}">{nice_date(p['date'], lang)}</time>'
    meta_line = f"{s['by']}・{when}・{minutes}{s['read']}" if lang == "ja" else f"{s['by']} {when}, {minutes} {s['read']}."
    if p.get("updated") and p["updated"] != p["date"]:
        meta_line += f" {s['upd']} <time datetime=\"{p['updated']}\">{nice_date(p['updated'], lang)}</time>."
    src = sources(p["html"])
    src_html = ""
    if src:
        src_html = (f'<section class="post-src" aria-labelledby="src-h"><h2 id="src-h">{s["src_h"]}</h2><p>{s["src_p"]}</p><ol>'
                    + "".join(f'<li><a href="{h}" rel="noopener">{html.escape(t)}</a> <small>({html.escape(h.split("/")[2].removeprefix("www."))})</small></li>' for h, t in src)
                    + "</ol></section>")
    out = head(s, lang, title=html.escape(p.get("seotitle", p["title"])), description=html.escape(p["description"]), url=url,
               ogtype="article", ogtitle=html.escape(p["title"]), ld=ld, extra=extra)
    out += f"""<main id="main" class="post">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{s['home']}">Pipgrove</a> / <a href="{s['blog']}">{s['blog_label']}</a></nav>
  <header class="post-head">
    <h1>{html.escape(p['title'])}</h1>
    <p class="dek">{html.escape(p['description'])}</p>
    <p class="meta">{meta_line}</p>
  </header>
  {toc_html(p['html'], p['words'], lang)}
  <article class="prose">
{p['html']}
  </article>
  <aside class="cta" aria-label="Pipgrove">
    <img src="/assets/art/pip_cheer.webp" alt="" width="120" height="120" loading="lazy" decoding="async">
    <div><p class="cta-h">{s['cta_h']}</p><p>{s['cta_p']}</p>
    <div class="badges"><a class="badge" href="{s['app'].replace('ct=', 'ct=end-')}" data-play="{s['play'].replace('utm_medium=', 'utm_medium=end-')}" data-loc="end-cta">{APPLE_SVG}{s['badge']}</a><a class="badge play" href="{s['play'].replace('utm_medium=', 'utm_medium=end-')}" data-loc="end-cta">{PLAY_SVG}{s['play_badge']}</a></div></div>
  </aside>
  {faq_html}
  {src_html}
  <section class="more" aria-labelledby="more-h"><h2 id="more-h">{s['more']}</h2><ul>{more}</ul></section>
</main>
<div class="appbar" data-appbar hidden><a href="{s['app']}" data-play="{s['play']}" data-loc="appbar"><img src="/assets/icon.png" alt="" width="36" height="36"><span><b>{s['bar_t']}</b><small>{s['bar_s']}</small></span><em>{s['bar_get']}</em></a><button type="button" aria-label="{s['bar_x']}">&times;</button></div>
"""
    return out + foot(s)


def index_page(posts, lang, blogs):
    s = S[lang]
    url = SITE + s["blog"]
    ld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Blog", "name": s["idx_og"], "url": url, "inLanguage": lang,
        "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": SITE + p["path"], "datePublished": p["date"]} for p in posts]},
        ensure_ascii=False) + "</script>"
    out = head(s, lang, title=s["idx_title"], description=s["idx_desc"], url=url, ogtype="website", ogtitle=s["idx_og"], ld=ld,
               extra=alt_links(blogs) if len(blogs) > 1 else "")
    u = UX[lang]
    card_list = [f"""<li class="card" data-cat="{category(p['slug'])}"><a href="{p['path']}"><img src="{p['image']}" alt="" width="96" height="96" loading="lazy" decoding="async"><span><b>{html.escape(p['title'])}</b><small>{html.escape(p['description'])}</small></span></a></li>""" for p in posts]
    if len(posts) >= 8:
        # One app card after the sixth post; ct=idx-... keeps these taps apart in App Store Connect
        app_card = (f'<li class="app-card"><div><p class="tip-h">{u["idx_app_h"]}</p><p>{u["idx_app_p"]}</p>'
                    f'<div class="badges"><a class="badge" href="{s["app"].replace("ct=", "ct=idx-")}" data-loc="idx-card">{APPLE_SVG}{s["badge"]}</a>'
                    f'<a class="badge play" href="{s["play"].replace("utm_medium=", "utm_medium=idx-")}" data-loc="idx-card">{PLAY_SVG}{s["play_badge"]}</a></div></div></li>')
        card_list.insert(6, app_card)
    cards = "".join(card_list)
    used = {category(p["slug"]) for p in posts}
    filters = ""
    if len(posts) >= 8 and len(used) > 1:
        chips = f'<button type="button" aria-pressed="true" data-f="all">{u["all"]}</button>' + "".join(
            f'<button type="button" aria-pressed="false" data-f="{c}">{html.escape(u[c])}</button>' for c in ("drinks", "foods", "habits") if c in used)
        filters = (f'<div class="filters" role="group" aria-label="{u['topics']}" hidden>{chips}</div>'
                   '<script>(function(){var g=document.querySelector(".filters");if(!g)return;g.hidden=false;'
                   'g.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var f=b.dataset.f;'
                   'g.querySelectorAll("button").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});'
                   'document.querySelectorAll(".cards > li").forEach(function(c){c.hidden=f!=="all"&&(c.classList.contains("app-card")||c.dataset.cat!==f)})})})();</script>')
    out += f"""<main id="main" class="blog-index">
  <header class="post-head"><h1>{s['idx_h1']}</h1><p class="dek">{s['idx_dek']}</p></header>
  <ul class="cards">{cards}</ul>
</main>
"""
    if filters:
        out = out.replace('<ul class="cards">', filters + '\n  <ul class="cards">', 1)
    return out + foot(s)


def main():
    posts = sorted((parse(f) for f in (ROOT / "content/blog").glob("*.md")), key=lambda p: p["date"], reverse=True)
    blogs = {l: S[l]["blog"] for l in S if any(p["lang"] == l for p in posts)}
    for lang in S:
        mine = [p for p in posts if p["lang"] == lang]
        for p in mine:
            d = ROOT / p["path"].strip("/")
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(post_page(p, [o for o in mine if o is not p]), encoding="utf-8")
        d = ROOT / ABOUT[lang].strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(about_page(lang), encoding="utf-8")
        if mine:
            d = ROOT / S[lang]["blog"].strip("/")
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(index_page(mine, lang, blogs), encoding="utf-8")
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
        urls.append((ABOUT[lang], today, "0.5", alt_xml(ABOUT)))
        if mine:
            urls.append((S[lang]["blog"], today, "0.8", alt_xml(blogs)))
            urls += [(p["path"], p.get("updated", p["date"]), "0.7", "") for p in mine]
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n') + "".join(
        f"  <url><loc>{SITE}{u}</loc><lastmod>{m}</lastmod><priority>{pr}</priority>{a}</url>\n" for u, m, pr, a in urls) + "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")
    print(f"built {len(posts)} posts")


if __name__ == "__main__":
    main()
