// Small interactive tools for blog posts. A post opts in with <div class="tool" data-tool="..." data-lang="en|pt|tr"></div>.
// No tracking beyond one GA event per tool; detox progress stays in this browser only.
(function () {
  var CUBE = 4; // grams of sugar in one sugar cube / teaspoon
  var T = {
    en: {
      title: "Your daily added sugar", sub: "Tap what you had on a typical day.",
      limit: "Daily limit", women: "Women (25 g)", men: "Men (36 g)", kids: "Kids (25 g)",
      grams: "grams of added sugar", cubes: "sugar cubes", of: "of your daily limit", year: "a year at this pace",
      ok: "Nicely under the limit. Keep it there.", near: "Close to the limit. One swap a day makes a big difference.",
      over: "Over the limit. Start with the biggest item on your list.",
      note: "Typical US label values. Check your own labels: 4 g of added sugar is about one cube.",
      items: [["Can of soda (12 oz)", 39], ["Sweet coffee drink", 30], ["Candy bar", 25], ["Glass of juice drink", 24],
        ["Flavored yogurt", 12], ["Bowl of sweet cereal", 12], ["Cookie", 8], ["Scoop of ice cream", 14], ["Spoon of sugar in tea", 4], ["Granola bar", 9]]
    },
    pt: {
      title: "Seu açúcar adicionado por dia", sub: "Toque no que você consumiu num dia comum.",
      limit: "Limite diário", women: "Mulheres (25 g)", men: "Homens (36 g)", kids: "Crianças (25 g)",
      grams: "gramas de açúcar adicionado", cubes: "cubos de açúcar", of: "do seu limite diário", year: "por ano nesse ritmo",
      ok: "Bem abaixo do limite. Continue assim.", near: "Perto do limite. Uma troca por dia já faz muita diferença.",
      over: "Acima do limite. Comece pelo item maior da sua lista.",
      note: "Valores típicos de rótulos. Confira os seus: 4 g de açúcar adicionado equivalem a cerca de um cubo.",
      items: [["Lata de refrigerante (350 ml)", 37], ["Café adoçado ou cappuccino", 25], ["Barra de chocolate", 25], ["Copo de suco de caixinha", 22],
        ["Iogurte com sabor", 12], ["Tigela de cereal açucarado", 12], ["Biscoito recheado (3 un.)", 15], ["Bola de sorvete", 14], ["Colher de açúcar no café", 4], ["Brigadeiro", 8]]
    },
    tr: {
      title: "Günlük eklenmiş şekerin", sub: "Sıradan bir günde neler tükettiğini işaretle.",
      limit: "Günlük sınır", women: "Kadın (25 g)", men: "Erkek (36 g)", kids: "Çocuk (25 g)",
      grams: "gram eklenmiş şeker", cubes: "küp şeker", of: "günlük sınıra oranı", year: "bu hızla yılda",
      ok: "Sınırın epey altında. Böyle devam.", near: "Sınıra yakın. Günde tek bir değişiklik bile çok şey değiştirir.",
      over: "Sınırın üstünde. Listendeki en büyük kalemden başla.",
      note: "Tipik etiket değerleri. Kendi etiketlerine bak: 4 g eklenmiş şeker yaklaşık bir küp şekerdir.",
      items: [["Kutu kola (330 ml)", 35], ["Şekerli kahve / frappe", 30], ["Çikolata bar", 25], ["Bir bardak meyve suyu (kutu)", 22],
        ["Meyveli yoğurt", 12], ["Kase şekerli mısır gevreği", 12], ["Kremalı bisküvi (3 adet)", 15], ["Bir top dondurma", 14], ["Çaya bir küp şeker", 4], ["Bir dilim baklava", 20]]
    },
    de: {
      title: "Dein freier Zucker pro Tag", sub: "Tippe an, was du an einem normalen Tag isst und trinkst.",
      limit: "Tagesgrenze", lims: [["WHO-Idealwert (25 g)", 25], ["WHO-Obergrenze (50 g)", 50]],
      grams: "Gramm freier Zucker", cubes: "Teelöffel Zucker", of: "deiner Tagesgrenze", year: "pro Jahr in diesem Tempo",
      ok: "Gut unter der Grenze. Weiter so.", near: "Nah an der Grenze. Ein Tausch pro Tag macht viel aus.",
      over: "Über der Grenze. Fang mit dem größten Posten auf deiner Liste an.",
      note: "Typische Werte von Etiketten in Deutschland, je nach Marke verschieden. Ein Teelöffel Zucker hat etwa 4 g.",
      items: [["Cola, 0,33-l-Dose", 35], ["Apfelsaft, Glas 0,2 l", 20], ["Fruchtjoghurt, 150 g", 18], ["Schokoriegel", 25],
        ["Gezuckerte Frühstücksflocken, Schale", 12], ["Nuss-Nougat-Creme, 1 Brot", 9], ["Kaffee mit 2 TL Zucker", 8], ["Gummibärchen, Handvoll (25 g)", 12], ["Eiskugel", 14], ["Müsliriegel", 9]]
    },
    ja: {
      title: "あなたの1日の砂糖（遊離糖類）", sub: "ふだんの1日に口にしたものをタップしてください。",
      limit: "1日の目安", lims: [["WHOの理想値（25g）", 25], ["WHOの上限（50g）", 50]],
      grams: "gの砂糖", cubes: "個の角砂糖", of: "（1日の目安に対して）", year: "このペースだと1年で",
      ok: "目安を十分下回っています。この調子で。", near: "目安に近づいています。1日1つの置き換えで大きく変わります。",
      over: "目安を超えています。リストのいちばん大きいものから見直してみましょう。",
      note: "日本の一般的な商品の表示をもとにした目安です（炭水化物の量をほぼ砂糖とみなしています）。商品によって異なるので表示を確認してください。角砂糖1個は約4gとしています。",
      items: [["コーラ 500mlペットボトル", 57], ["加糖の缶コーヒー 185ml", 13], ["スポーツドリンク 500ml", 31], ["果汁100%オレンジジュース 200ml", 21],
        ["菓子パン 1個", 25], ["板チョコ 半分（25g）", 13], ["加糖ヨーグルト 1個", 12], ["アイス 1個", 20], ["カフェラテ（シロップ入り）", 20], ["どら焼き 1個", 25]]
    }
  };

  function ev(name) { try { window.gtag && gtag("event", "tool_used", { tool: name }); } catch (e) {} }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function cubes(box, g, limit) {
    box.textContent = "";
    var n = Math.round(g / CUBE), lim = Math.round(limit / CUBE);
    for (var i = 0; i < Math.min(n, 60); i++) box.appendChild(el("i", i >= lim ? "over" : ""));
    if (n > 60) box.appendChild(el("span", "more-cubes", "+" + (n - 60)));
  }

  function sugarCalc(root, L) {
    var s = T[L] || T.en, counts = s.items.map(function () { return 0; }), limit = 25, used = false;
    root.appendChild(el("p", "tool-h", s.title));
    root.appendChild(el("p", "tool-sub", s.sub));
    var lim = el("div", "seg"); lim.setAttribute("role", "group"); lim.setAttribute("aria-label", s.limit);
    (s.lims || [[s.women, 25], [s.men, 36], [s.kids, 25]]).forEach(function (o, i) {
      var b = el("button", i === 0 ? "on" : "", o[0]); b.type = "button";
      b.onclick = function () { limit = o[1]; [].forEach.call(lim.children, function (c) { c.classList.remove("on"); }); b.classList.add("on"); draw(); };
      lim.appendChild(b);
    });
    root.appendChild(lim);
    var list = el("ul", "items");
    s.items.forEach(function (it, i) {
      var li = el("li"), name = el("span", "nm", it[0]), g = el("small", "", it[1] + " g");
      var minus = el("button", "st", "−"), plus = el("button", "st", "+"), n = el("b", "n", "0");
      minus.type = plus.type = "button"; minus.setAttribute("aria-label", "−1 " + it[0]); plus.setAttribute("aria-label", "+1 " + it[0]);
      minus.onclick = function () { counts[i] = Math.max(0, counts[i] - 1); n.textContent = counts[i]; draw(); };
      plus.onclick = function () { counts[i] = Math.min(9, counts[i] + 1); n.textContent = counts[i]; draw(); if (!used) { used = true; ev("sugar_calc"); } };
      name.appendChild(g); li.append(name, minus, n, plus); list.appendChild(li);
    });
    root.appendChild(list);
    var out = el("div", "out"), big = el("p", "big"), cb = el("div", "cubes"), verdict = el("p", "verdict");
    out.setAttribute("aria-live", "polite"); out.append(big, cb, verdict); root.appendChild(out);
    root.appendChild(el("p", "tool-note", s.note));
    function draw() {
      var g = counts.reduce(function (a, c, i) { return a + c * s.items[i][1]; }, 0), pct = Math.round(g / limit * 100);
      var kg = (g * 365 / 1000).toFixed(1);
      var head = "<b>" + g + "</b> " + s.grams + " · <b>" + Math.round(g / CUBE) + "</b> " + s.cubes + " · ";
      if (L === "ja") head = "<b>" + g + "</b>" + s.grams + "・<b>" + Math.round(g / CUBE) + "</b>" + s.cubes + "・";
      big.innerHTML = head +
        (L === "ja" ? "<b>" + pct + "%</b>" + s.of + "<br><small>" + s.year + kg + "kg</small>"
          : L === "tr" ? s.of + " <b>%" + pct + "</b><br><small>" + s.year + " " + kg.replace(".", ",") + " kg</small>"
          : L === "de" ? "<b>" + pct + " %</b> " + s.of + "<br><small>" + kg.replace(".", ",") + " kg " + s.year + "</small>"
                    : "<b>" + pct + "%</b> " + s.of + "<br><small>" + kg + " kg " + s.year + "</small>");
      cubes(cb, g, limit);
      verdict.textContent = g === 0 ? "" : pct <= 70 ? s.ok : pct <= 100 ? s.near : s.over;
      verdict.className = "verdict " + (pct <= 70 ? "good" : pct <= 100 ? "mid" : "bad");
    }
    draw();
  }

  var DRINKS = {
    en: { h: "Pick a drink, see the sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Values from US nutrition labels. One cube is about 4 g. Red cubes go past the 25 g daily limit the American Heart Association suggests for women.",
      list: [["Coca-Cola, 12 oz can", 39], ["Coca-Cola, 20 oz bottle", 65], ["Pepsi, 12 oz can", 41], ["Sprite, 12 oz can", 38],
        ["Dr Pepper, 12 oz can", 39], ["Mountain Dew, 12 oz can", 46], ["Red Bull, 8.4 oz can", 27], ["Coke Zero / Diet Coke", 0]] },
    juice: { h: "Juice vs. fruit vs. soda, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Juice and fruit values from USDA FoodData Central, soda from the US label. One cube is about 4 g. Red cubes go past 25 g, the WHO's ideal daily cap on free sugars, which includes 100% juice but not whole fruit.",
      list: [["Orange juice, 8 oz glass", 21], ["Orange juice, 12 oz", 31], ["Orange juice, 16 oz", 42], ["Apple juice, 8 oz glass", 24],
        ["Whole medium orange", 12], ["Coca-Cola, 12 oz can", 39]] },
    milk: { h: "Milk and milk alternatives, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Per 1 cup (8 oz). Dairy values from USDA FoodData Central, plant milks are typical US label values. One cube is about 4 g. The sugar in plain milk is lactose, which does not count as added sugar; in chocolate milk and sweetened plant milks part of it is added.",
      list: [["Whole milk", 12], ["Skim milk", 12], ["Lactose-free milk", 12], ["Chocolate milk, low-fat", 24],
        ["Oat milk, original", 7], ["Almond milk, sweetened", 7], ["Almond milk, unsweetened", 0], ["Soy milk, unsweetened", 1]] },
    sut: { h: "Süt ve sütlü içecekler, küp şekerle", of: "şeker", about: "yaklaşık", cubes: "küp şeker", none: "küp yok", limit: 25,
      note: "200 ml su bardağı için tipik etiket değerleri; markaya göre değişir, kendi etiketine bak. Bir küp yaklaşık 4 g. Sade sütteki şeker laktozdur ve eklenmiş şeker sayılmaz; kakaolu sütte ve şekerli bitki sütlerinde bir kısmı eklenmiştir.",
      list: [["Süt (tam yağlı ya da yarım yağlı)", 10], ["Laktozsuz süt", 10], ["Kakaolu süt", 20], ["Ayran", 6],
        ["Sade kefir", 8], ["Yulaf sütü", 8], ["Badem sütü, şekersiz", 0]] },
    yogurt: { h: "Yogurt, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Plain yogurt values estimated from USDA FoodData Central per 6 oz (170 g); flavored and plant yogurts are typical US label values and vary a lot by brand, so check yours. One cube is about 4 g. In plain yogurt the sugar is lactose from milk, which does not count as added sugar.",
      list: [["Plain whole-milk yogurt, 6 oz", 8], ["Plain low-fat yogurt, 6 oz", 12], ["Plain nonfat Greek yogurt, 6 oz", 5], ["Plain skyr, 5.3 oz", 4],
        ["Fruit-flavored yogurt, 6 oz (typical)", 19], ["Flavored Greek yogurt, 5.3 oz (typical)", 14], ["Low-sugar flavored yogurt (typical)", 5], ["Unsweetened plant yogurt (typical)", 1]] },
    sauces: { h: "Ketchup and other sauces, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Typical US label values; brands vary, so check yours. One cube is about 4 g. Red cubes go past the 25 g daily added sugar limit the American Heart Association suggests for women.",
      list: [["Ketchup, 1 packet", 2], ["Ketchup, 1 tbsp", 4], ["Ketchup, 3 tbsp (burger and fries)", 12], ["BBQ sauce, 2 tbsp (typical)", 15],
        ["Sweet chili sauce, 2 tbsp (typical)", 12], ["Honey mustard, 2 tbsp (typical)", 6], ["No sugar added ketchup, 1 tbsp", 0], ["Yellow mustard, 1 tsp", 0]] },
    wine: { h: "Wine vs. soda, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Typical values: dry wines from USDA FoodData Central per 5 oz (148 ml) glass, sparkling from EU sweetness bands, sweet wines vary a lot by bottle. One cube is about 4 g. The cubes show sugar only; alcohol adds most of a glass of wine's calories.",
      list: [["Dry red wine, 5 oz", 1], ["Dry white wine, 5 oz", 1], ["Brut sparkling, 5 oz", 2], ["Extra dry prosecco, 5 oz", 2],
        ["Off-dry riesling, 5 oz (typical)", 5], ["Moscato, 5 oz (typical)", 12], ["Port, 3 oz pour (typical)", 9], ["Coca-Cola, 12 oz can", 39]] },
    suco: { h: "Suco, néctar e refrigerante em cubos de açúcar", of: "de açúcar", about: "cerca de", cubes: "cubos de açúcar", none: "nenhum cubo", limit: 25,
      note: "Valores típicos de rótulos no Brasil para um copo de 200 ml; mudam de marca para marca, então confira o seu. Um cubo tem cerca de 4 g. Para a OMS, o açúcar de todo suco, até o integral, conta como açúcar livre; o da fruta inteira, não.",
      list: [["Suco de laranja integral, 200 ml", 17], ["Suco de uva integral, 200 ml", 30], ["Néctar de fruta, 200 ml (típico)", 22],
        ["Refresco em pó com açúcar, 200 ml (típico)", 18], ["Água de coco, 200 ml", 10], ["Refrigerante de cola, 200 ml", 21], ["Laranja inteira média", 12]] },
    iogurte: { h: "Iogurte em cubos de açúcar", of: "de açúcar", about: "cerca de", cubes: "cubos de açúcar", none: "nenhum cubo", limit: 25,
      note: "Valores típicos de rótulos no Brasil; mudam bastante de marca para marca, então confira o seu. Um cubo tem cerca de 4 g. No iogurte natural o açúcar é a lactose do leite, que não conta como açúcar adicionado.",
      list: [["Iogurte natural integral, pote 170 g", 8], ["Iogurte natural desnatado, pote 170 g", 10], ["Iogurte grego zero açúcar, 100 g", 4],
        ["Iogurte grego tradicional, 100 g (típico)", 12], ["Iogurte de morango, pote 170 g (típico)", 22], ["Bebida láctea, 200 ml (típico)", 26]] },
    "yogurt-tr": { h: "Yoğurt ve kefir, küp şekerle", of: "şeker", about: "yaklaşık", cubes: "küp şeker", none: "küp yok", limit: 25,
      note: "Tipik etiket değerleri; markaya göre değişir, kendi etiketine bak. Bir küp yaklaşık 4 g. Sade yoğurttaki şeker sütten gelen laktozdur ve eklenmiş şeker sayılmaz; meyveli ürünlerde bir kısmı eklenmiştir.",
      list: [["Sade yoğurt, 1 kase (200 g)", 8], ["Süzme yoğurt, 1 kase (150 g)", 5], ["Meyveli yoğurt, 1 kap (110 g, tipik)", 14],
        ["Ayran, 200 ml", 6], ["Sade kefir, 200 ml", 8], ["Meyveli kefir, 200 ml (tipik)", 18]] },
    beer: { h: "Beer and the beer aisle, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Regular and light beer from USDA FoodData Central per 12 oz (355 ml); the other drinks are typical US label values and vary a lot by brand, so check yours. One cube is about 4 g. The cubes show sugar only; alcohol adds most of a beer's calories.",
      list: [["Regular beer, 12 oz", 0], ["Light beer, 12 oz", 0], ["Non-alcoholic beer, 12 oz (typical)", 6], ["Hard seltzer, 12 oz (typical)", 1],
        ["Hard cider, 12 oz (typical)", 20], ["Hard lemonade, 11.2 oz (typical)", 30], ["Coca-Cola, 12 oz can", 39]] },
    cerveja: { h: "Cerveja e bebidas da geladeira em cubos de açúcar", of: "de açúcar", about: "cerca de", cubes: "cubos de açúcar", none: "nenhum cubo", limit: 25,
      note: "Valores típicos por lata de 350 ml; a cerveja comum segue o USDA FoodData Central, as demais variam muito de marca para marca, então confira a tabela. Um cubo tem cerca de 4 g. Os cubos mostram só o açúcar; a maior parte das calorias da cerveja vem do álcool.",
      list: [["Cerveja pilsen, lata 350 ml", 0], ["Cerveja puro malte, lata 350 ml", 0], ["Cerveja sem álcool, lata 350 ml (típico)", 8],
        ["Drink pronto tipo ice, 350 ml (típico)", 22], ["Sidra, 350 ml (típico)", 25], ["Refrigerante de cola, lata 350 ml", 37]] },
    sports: { h: "Sports drinks, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Gatorade Thirst Quencher values from the US label (34 g per 20 oz), other bottle sizes scaled from it; Powerade is a typical US label value. Flavors and sizes vary, so check your bottle. One cube is about 4 g. Red cubes go past the AHA's 25 g a day suggested for most women.",
      list: [["Gatorade, 12 oz", 21], ["Gatorade, 20 oz bottle", 34], ["Gatorade, 28 oz bottle", 48], ["Gatorade, 32 oz bottle", 54],
        ["Gatorade Zero, 20 oz", 0], ["Powerade, 20 oz (typical)", 34], ["Coca-Cola, 20 oz bottle", 65]] },
    pao: { h: "Pães do dia a dia em cubos de açúcar", of: "de açúcar", about: "cerca de", cubes: "cubos de açúcar", none: "nenhum cubo", limit: 25,
      note: "Valores típicos de rótulos no Brasil; mudam bastante de marca para marca, então confira a tabela do seu pão. Um cubo tem cerca de 4 g. Os cubos mostram só açúcares; o amido do pão não aparece aqui.",
      list: [["Pão francês, 1 unidade (50 g)", 1], ["Pão de forma tradicional, 2 fatias (50 g)", 3], ["Pão de forma integral, 2 fatias (50 g)", 3],
        ["Bisnaguinha, 2 unidades (40 g)", 5], ["Pão doce ou rosca, 1 fatia (50 g)", 10], ["Panetone, 1 fatia (80 g)", 20], ["Tapioca, 1 disco (50 g de goma)", 0]] },
    pekmez: { h: "Pekmez ve kahvaltı tatlıları, küp şekerle", of: "şeker", about: "yaklaşık", cubes: "küp şeker", none: "küp yok", limit: 25,
      note: "Üzüm pekmezi için tipik olarak ağırlığının yaklaşık üçte ikisi şeker kabul edildi; markaya ve türe göre değişir, kendi etiketine bak. Kaşıklar seviye dolu. Bir küp yaklaşık 4 g. DSÖ pekmezi de serbest şeker sayar.",
      list: [["Üzüm pekmezi, 1 çay kaşığı", 5], ["Üzüm pekmezi, 1 tatlı kaşığı", 8], ["Üzüm pekmezi, 1 yemek kaşığı", 13],
        ["Tahin-pekmez, 1 yemek kaşığı (yarı yarıya)", 7], ["Keçiboynuzu pekmezi, 1 yemek kaşığı (tipik)", 12], ["Bal, 1 yemek kaşığı", 17], ["Toz şeker, 1 çay kaşığı", 4]] },
    bal: { h: "Bal ve kahvaltı tatlıları, küp şekerle", of: "şeker", about: "yaklaşık", cubes: "küp şeker", none: "küp yok", limit: 25,
      note: "Bal değerleri USDA FoodData Central'daki 100 g'da yaklaşık 82 g şekerden hesaplandı; pekmez ve reçel tipik değerler, markaya göre değişir. Kaşıklar seviye dolu kabul edildi. Bir küp yaklaşık 4 g. DSÖ bal ve pekmezi de serbest şeker sayar.",
      list: [["Bal, 1 çay kaşığı", 6], ["Bal, 1 tatlı kaşığı", 10], ["Bal, 1 yemek kaşığı", 17], ["Pekmez, 1 yemek kaşığı (tipik)", 13],
        ["Reçel, 1 yemek kaşığı (tipik)", 10], ["Toz şeker, 1 çay kaşığı", 4]] },
    sprite: { h: "Sprite and other sodas, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Sprite values from the US label (38 g per 12 oz can), other sizes scaled from it; the other sodas are typical US label values. Recipes differ by country, so check your bottle. One cube is about 4 g. Red cubes go past the AHA's 25 g a day suggested for most women.",
      list: [["Sprite, 7.5 oz mini can", 24], ["Sprite, 12 oz can", 38], ["Sprite, 16.9 oz bottle", 54], ["Sprite, 20 oz bottle", 63],
        ["Sprite Zero, 12 oz", 0], ["Coca-Cola, 12 oz can", 39], ["Mountain Dew, 12 oz can", 46]] },
    tapioca: { h: "Tapioca e recheios em cubos de açúcar", of: "de açúcar", about: "cerca de", cubes: "cubos de açúcar", none: "nenhum cubo", limit: 25,
      note: "Valores típicos; a goma de tapioca é quase só amido, que não aparece nos cubos. Recheios doces variam de marca para marca, então confira o rótulo. Colheres de sopa rasas (cerca de 20 g). Um cubo tem cerca de 4 g.",
      list: [["Tapioca simples, 1 disco (50 g de goma)", 0], ["Com queijo coalho", 0], ["Com coco ralado sem açúcar, 1 colher", 1],
        ["Com meia banana e canela", 7], ["Com 1 colher de doce de leite", 10], ["Com 1 colher de leite condensado", 11], ["Com 1 colher de creme de avelã", 11]] },
    hurma: { h: "Hurma ve kuru meyveler, küp şekerle", of: "şeker", about: "yaklaşık", cubes: "küp şeker", none: "küp yok", limit: 25,
      note: "Hurma değerleri USDA FoodData Central'dan hesaplandı (Medjool 100 g'da ~66 g, Deglet Noor ~63 g şeker); tane ağırlığı ortalama kabul edildi, tür ve boyuta göre değişir. Bir küp yaklaşık 4 g. Bütün meyvedeki şeker DSÖ'nün serbest şeker sınırına girmez ama kan şekerini yine de etkiler.",
      list: [["Küçük hurma (Deglet Noor), 1 tane", 5], ["İri hurma (Medjool), 1 tane", 16], ["İri hurma, 3 tane", 48],
        ["Kuru incir, 1 tane", 4], ["Kuru kayısı, 3 tane", 6], ["Orta boy elma, 1 tane", 19], ["Toz şeker, 1 çay kaşığı", 4]] },
    apple: { h: "Apples and apple products, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Fresh apple values from USDA FoodData Central (about 10 g of sugar per 100 g, with skin); applesauce, juice and dried apple are typical values and vary by brand, so check your label. One cube is about 4 g. Sugar inside a whole apple does not count as added or free sugar; juice does, by WHO's definition.",
      list: [["Small apple (about 150 g)", 15], ["Medium apple (about 180 g)", 19], ["Large apple (about 220 g)", 23], ["Apple slices, 1 cup", 13],
        ["Unsweetened applesauce, 1/2 cup", 11], ["Sweetened applesauce, 1/2 cup (typical)", 18], ["Apple juice, 8 oz glass", 24], ["Dried apple rings, small handful (25 g)", 14]] },
    frutas: { h: "Frutas em cubos de açúcar", of: "de açúcar", about: "cerca de", cubes: "cubos de açúcar", none: "nenhum cubo", limit: 25,
      note: "Valores aproximados calculados do USDA FoodData Central por porção comum; variam com a variedade e o ponto de maturação. Um cubo tem cerca de 4 g. O açúcar da fruta inteira não conta como açúcar livre para a OMS; o de suco, sim.",
      list: [["Morangos, 1 xícara (150 g)", 7], ["Melancia, 1 fatia média (200 g)", 12], ["Mamão papaia, meia unidade (150 g)", 12],
        ["Laranja, 1 média", 12], ["Maçã, 1 média", 19], ["Banana prata, 1 média (cerca de 80 g)", 10], ["Manga, 1 xícara em cubos (165 g)", 23], ["Uva, 1 xícara (150 g)", 23]] },
    cay: { h: "Çaya giden şeker, küp şekerle", of: "şeker", about: "yaklaşık", cubes: "küp şeker", none: "küp yok", limit: 25,
      note: "Bir küp şeker markaya göre yaklaşık 2,5 ile 4 g arasında; burada çaya atılan bir küp yaklaşık 3 g kabul edildi. Gösterilen küpler 4 g'lık standart küptür. Kırmızı küpler DSÖ'nün ideal günlük 25 g serbest şeker sınırını aşan kısım.",
      list: [["1 bardak, 1 küp şeker", 3], ["1 bardak, 2 küp şeker", 6], ["Günde 4 bardak, 2'şer küp", 24], ["Günde 6 bardak, 2'şer küp", 36],
        ["Günde 8 bardak, 2'şer küp", 48], ["Günde 6 bardak, yarımşar küp", 9], ["Şekersiz çay, kaç bardak olursa", 0]] },
    monster: { h: "Monster and other energy drinks, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Monster Energy values from the US label (54 g per 16 oz can), other sizes scaled from it; Red Bull and Coca-Cola from their US labels. Recipes differ by country and flavor, so check your can. One cube is about 4 g. Red cubes go past the AHA's 25 g a day suggested for most women.",
      list: [["Monster Energy, 12 oz (scaled)", 41], ["Monster Energy, 16 oz can", 54], ["Monster Energy, 500 ml can (EU)", 55], ["Monster Energy, 24 oz can (scaled)", 81],
        ["Monster Zero Ultra, 16 oz", 0], ["Red Bull, 8.4 oz can", 27], ["Coca-Cola, 12 oz can", 39]] },
    dew: { h: "Mountain Dew and other sodas, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Mountain Dew values from the US label (46 g per 12 oz can, 77 g per 20 oz bottle), other sizes scaled from the can; Coca-Cola and Sprite from their US labels. Recipes differ by country and flavor, so check your bottle. One cube is about 4 g. Red cubes go past the AHA's 25 g a day suggested for most women.",
      list: [["Mountain Dew, 7.5 oz mini can", 29], ["Mountain Dew, 12 oz can", 46], ["Mountain Dew, 16.9 oz bottle", 65], ["Mountain Dew, 20 oz bottle", 77],
        ["Mtn Dew Zero Sugar, 12 oz", 0], ["Coca-Cola, 12 oz can", 39], ["Sprite, 12 oz can", 38]] },
    pepper: { h: "Dr Pepper and other sodas, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Dr Pepper values from the US labels (39 g per 12 oz can, 65 g per 20 oz bottle); Coca-Cola, Pepsi and Mountain Dew from their US labels. Recipes differ by country and flavor, so check your bottle. One cube is about 4 g. Red cubes go past the AHA's 25 g a day suggested for most women.",
      list: [["Dr Pepper, 7.5 oz mini can", 24], ["Dr Pepper, 12 oz can", 39], ["Dr Pepper, 16.9 oz bottle", 55], ["Dr Pepper, 20 oz bottle", 65],
        ["Dr Pepper Zero Sugar, 12 oz", 0], ["Coca-Cola, 12 oz can", 39], ["Mountain Dew, 12 oz can", 46]] },
    sweettea: { h: "Sweet tea, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Chick-fil-A, McDonald's and Pure Leaf values from their US nutrition information (Dec 2026); fountain drinks are measured as served, with standard ice. Homemade tea assumes 1 cup of sugar (about 200 g) per gallon. Recipes and cup sizes change, so check your own. One cube is about 4 g. Red cubes go past the AHA's 25 g a day suggested for most women.",
      list: [["Homemade, 8 oz glass (1 cup sugar per gallon)", 13], ["Homemade, 16 oz glass", 25], ["Chick-fil-A, small", 22], ["Chick-fil-A, medium", 30], ["Chick-fil-A, large", 44],
        ["McDonald's, small", 40], ["Pure Leaf Sweet Tea, 18.5 oz bottle", 42], ["Unsweet tea, any size", 0]] },
    pepsi: { h: "Pepsi and other sodas, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", none: "no cubes", limit: 25,
      note: "Pepsi values from the US labels (41 g per 12 oz can, 69 g per 20 oz bottle); the mini can and 16.9 oz bottle are scaled from the can. Coca-Cola, Dr Pepper and Mountain Dew from their US labels. Recipes differ by country and flavor, so check your bottle. One cube is about 4 g. Red cubes go past the AHA's 25 g a day suggested for most women.",
      list: [["Pepsi, 7.5 oz mini can (scaled)", 26], ["Pepsi, 12 oz can", 41], ["Pepsi, 16.9 oz bottle (scaled)", 58], ["Pepsi, 20 oz bottle", 69],
        ["Pepsi Zero Sugar, 12 oz", 0], ["Coca-Cola, 12 oz can", 39], ["Mountain Dew, 12 oz can", 46]] },
    zero: { h: "Refrigerante comum ou zero, em cubos de açúcar", of: "de açúcar", about: "cerca de", cubes: "cubos de açúcar", none: "nenhum cubo", limit: 25,
      note: "Refrigerante de cola calculado com cerca de 10,6 g de açúcar por 100 ml; o guaraná é um valor típico e muda de marca para marca, então confira o rótulo. Um cubo tem cerca de 4 g. Os cubos vermelhos passam dos 25 g por dia que a OMS considera o ideal de açúcar livre.",
      list: [["Cola comum, copo 200 ml", 21], ["Cola comum, lata 350 ml", 37], ["Cola comum, garrafa 600 ml", 64], ["Guaraná comum, lata 350 ml (típico)", 35],
        ["Cola zero, lata 350 ml", 0], ["Guaraná zero, lata 350 ml", 0], ["Água com gás e limão", 0]] },
    bitter: { h: "Çikolata türleri, küp şekerle", of: "şeker", about: "yaklaşık", cubes: "küp şeker", none: "küp yok", limit: 25,
      note: "Porsiyon 20 g (yaklaşık 3-4 kare). %70-85 ve %60-69 değerleri USDA FoodData Central'dan, diğerleri tipik etiket değerleri; markaya göre değişir, kendi etiketine bak. Bir küp yaklaşık 4 g.",
      list: [["Bitter %90, 20 g (tipik)", 2], ["Bitter %85, 20 g (tipik)", 3], ["Bitter %70, 20 g", 5], ["Bitter %60, 20 g", 7],
        ["Sütlü çikolata, 20 g", 10], ["Beyaz çikolata, 20 g", 12], ["Bitter %70, 80 g tablet", 19], ["Sütlü çikolata, 80 g tablet", 42]] },
    cranberry: { h: "Cranberry drinks and snacks, in sugar cubes", of: "of sugar", about: "about", cubes: "sugar cubes", cube1: "sugar cube", none: "no cubes", limit: 25,
      note: "Fresh cranberries from USDA FoodData Central (about 4 g of sugar per 100 g); the other values are typical US labels for an 8 oz (240 ml) glass or the serving shown and vary a lot by brand, so check yours. One cube is about 4 g. Red cubes go past the AHA's 25 g a day suggested for most women.",
      list: [["Cranberry juice cocktail, 8 oz (typical)", 28], ["100% juice cranberry blend, 8 oz (typical)", 28], ["Light cranberry cocktail, 8 oz (typical)", 10],
        ["Pure unsweetened cranberry juice, 8 oz (typical)", 9], ["Diet cranberry drink, 8 oz", 0], ["Fresh cranberries, 1 cup (100 g)", 4], ["Sweetened dried cranberries, 1/4 cup (typical)", 28], ["Canned cranberry sauce, 1/4 cup (typical)", 22]] },
    cafe: { h: "Açúcar no café ao longo do dia, em cubos", of: "de açúcar", about: "cerca de", cubes: "cubos de açúcar", cube1: "cubo de açúcar", none: "nenhum cubo", limit: 25,
      note: "Uma colher de chá rasa de açúcar tem cerca de 4 g, e um sachê costuma ter 5 g; confira a sua medida. Um cubo tem cerca de 4 g. Os cubos vermelhos passam dos 25 g por dia que a OMS considera o ideal de açúcar livre.",
      list: [["1 cafezinho, 1 colher de chá", 4], ["1 cafezinho, 2 colheres de chá", 8], ["4 cafezinhos, 2 colheres cada", 32], ["6 cafezinhos, 2 colheres cada", 48],
        ["4 cafezinhos, meia colher cada", 8], ["1 sachê de açúcar (5 g)", 5], ["Café sem açúcar, quantos forem", 0]] },
    leite: { h: "Leite e bebidas com leite, em cubos de açúcar", of: "de açúcar", about: "cerca de", cubes: "cubos de açúcar", cube1: "cubo de açúcar", none: "nenhum cubo", limit: 25,
      note: "Por copo de 200 ml, salvo indicação. Leite de vaca: cerca de 5 g de açúcar (lactose) por 100 g (USDA FoodData Central); rótulos no Brasil mostram de 4,5 a 5 g por 100 ml. Leite em pó: rótulo do Ninho Integral. Os demais são valores típicos de rótulos no Brasil e mudam de marca para marca, então confira o seu. Um cubo tem cerca de 4 g. No leite puro o açúcar é a lactose, que não conta como açúcar adicionado.",
      list: [["Leite integral", 10], ["Leite desnatado", 10], ["Leite zero lactose", 10], ["Leite em pó integral, 2 colheres de sopa (25 g)", 9], ["Achocolatado pronto (típico)", 22],
        ["Bebida láctea (típico)", 26], ["Leite fermentado, frasco 80 ml (típico)", 12], ["Leite condensado, 1 colher de sopa", 11],
        ["Bebida de aveia original (típico)", 8], ["Bebida de amêndoas sem açúcar", 0]] },
    muz: { h: "Muz ve muzlu ürünler, küp şekerle", of: "şeker", about: "yaklaşık", cubes: "küp şeker", none: "küp yok", limit: 25,
      note: "Taze muz değerleri USDA FoodData Central'dan (100 g'da yaklaşık 12 g şeker, kabuksuz ağırlık). Muz cipsi ve muzlu süt tipik değerlerdir, markaya göre değişir; kendi etiketine bak. Bir küp yaklaşık 4 g. Bütün meyvedeki şeker DSÖ'ye göre serbest şeker sayılmaz.",
      list: [["Küçük muz (yaklaşık 100 g)", 12], ["Orta boy muz (yaklaşık 120 g)", 14], ["Büyük muz (yaklaşık 135 g)", 17], ["Yarım orta boy muz", 7],
        ["Muz cipsi, 1 avuç (30 g, tipik)", 10], ["Hazır muzlu süt, 200 ml (tipik)", 22], ["Orta boy elma, 1 tane", 19]] },
    ja: { h: "飲み物を選んで、砂糖を角砂糖で見てみよう", of: "の砂糖", about: "角砂糖", cubes: "個分", cube1: "個分", none: "角砂糖なし", limit: 25,
      note: "コカ・コーラは日本の表示（100mlあたり炭水化物11.3g）から計算。ほかの飲み物は一般的な商品の目安で、商品により異なります。角砂糖1個は約4g。赤い角砂糖はWHOの理想値25gを超えた分です。",
      list: [["コーラ コップ1杯 200ml", 23], ["コーラ 350ml缶", 40], ["コーラ 500mlペットボトル", 57], ["コーラ 1.5Lペットボトル", 170],
        ["サイダー 500ml（目安）", 50], ["スポーツドリンク 500ml（目安）", 31], ["コーラ ゼロ 500ml", 0]] },
    de: { h: "Getränk wählen, Zucker in Teelöffeln sehen", of: "Zucker", about: "etwa", cubes: "Teelöffel Zucker", cube1: "Teelöffel Zucker", none: "kein Zucker", limit: 25,
      note: "Cola mit etwa 10,6 g Zucker pro 100 ml berechnet; Saft, Limo und Eistee sind typische Werte und je nach Marke verschieden, also schau aufs Etikett. Ein Teelöffel hat etwa 4 g. Rote Würfel liegen über dem WHO-Idealwert von 25 g freiem Zucker pro Tag.",
      list: [["Cola, Glas 0,2 l", 21], ["Cola, Dose 0,33 l", 35], ["Cola, Flasche 0,5 l", 53], ["Cola, Flasche 1 l", 106],
        ["Apfelsaft, Glas 0,2 l (typisch)", 20], ["Eistee, Flasche 0,5 l (typisch)", 30], ["Cola Zero, Dose 0,33 l", 0]] },
    tr: { h: "Bir içecek seç, küp şekeri gör", of: "şeker", about: "yaklaşık", cubes: "küp şeker", none: "küp yok", limit: 25,
      note: "Kola değerleri 100 ml'de yaklaşık 10,6 g şekerle hesaplandı; nektar tipik bir değer. Kendi etiketine bak. Bir küp yaklaşık 4 g. Kırmızı küpler DSÖ'nün ideal günlük 25 g serbest şeker sınırını aşan kısım.",
      list: [["Kola, 200 ml bardak", 21], ["Kola, 330 ml kutu", 35], ["Kola, 500 ml şişe", 53], ["Kola, 1 litre", 106],
        ["Red Bull, 250 ml kutu", 27], ["Meyve nektarı, 200 ml (tipik)", 22], ["Şekersiz kola (Zero / Light)", 0]] }
  };

  function drinkCubes(root, lang) {
    var set = root.getAttribute("data-set"), D = DRINKS[set] || DRINKS[lang] || DRINKS.en, drinks = D.list;
    root.appendChild(el("p", "tool-h", D.h));
    var row = el("div", "chips"), out = el("div", "out"), big = el("p", "big"), cb = el("div", "cubes"), used = false;
    row.setAttribute("role", "group"); row.setAttribute("aria-label", D.h);
    out.setAttribute("aria-live", "polite");
    drinks.forEach(function (d, i) {
      var b = el("button", i === 0 ? "on" : "", d[0]); b.type = "button";
      b.onclick = function () { [].forEach.call(row.children, function (c) { c.classList.remove("on"); }); b.classList.add("on"); show(d); if (!used) { used = true; ev("drink_cubes"); } };
      row.appendChild(b);
    });
    out.append(big, cb); root.append(row, out);
    root.appendChild(el("p", "tool-note", D.note));
    function show(d) {
      big.innerHTML = d[1] ? "<b>" + d[1] + " g</b> " + D.of + " · " + D.about + " <b>" + Math.round(d[1] / CUBE) + " " + (Math.round(d[1] / CUBE) === 1 && D.cube1 ? D.cube1 : D.cubes) + "</b>" : "<b>0 g</b> " + D.of + " · " + D.none;
      cubes(cb, d[1], D.limit);
    }
    show(drinks[0]);
  }

  var DETOX = {
    en: { h: "Your 7-day sugar detox checklist", note: "Your ticks are saved in this browser only.", all: "All 7 days done. That is a real reset.", of: " of 7 days done",
      days: [
        ["Day 1", "Find your sources", "Read the labels of 5 things you eat often and note the added sugar."],
        ["Day 2", "Swap your drink", "Replace one sweet drink with water, sparkling water or unsweetened tea."],
        ["Day 3", "Protein breakfast", "Start the day with eggs, yogurt, beans or nuts instead of a sweet breakfast."],
        ["Day 4", "Plan the danger zone", "Pick your craving time and write an if-then plan for it."],
        ["Day 5", "Clear the reach", "Move sweets out of sight and put fruit and nuts where they were."],
        ["Day 6", "Ride one wave", "When a craving hits, breathe slowly for 2 minutes or take a 15 minute walk."],
        ["Day 7", "Notice the change", "Taste a piece of fruit slowly. Write down what feels different."]] },
    pt: { h: "Seu checklist de 7 dias sem açúcar", note: "Suas marcações ficam salvas só neste navegador.", all: "Os 7 dias concluídos. Isso é um recomeço de verdade.", of: " de 7 dias concluídos",
      days: [
        ["Dia 1", "Ache suas fontes", "Leia o rótulo de 5 coisas que você come sempre e anote o açúcar adicionado."],
        ["Dia 2", "Troque a bebida", "Troque uma bebida doce por água, água com gás ou chá sem açúcar."],
        ["Dia 3", "Café da manhã com proteína", "Comece o dia com ovos, iogurte natural, feijão ou castanhas."],
        ["Dia 4", "Planeje a hora crítica", "Escolha o horário da vontade e escreva um plano se-então para ele."],
        ["Dia 5", "Tire do alcance", "Guarde os doces fora da vista e deixe frutas e castanhas no lugar."],
        ["Dia 6", "Atravesse uma onda", "Quando a vontade vier, respire devagar por 2 minutos ou caminhe 15 minutos."],
        ["Dia 7", "Perceba a mudança", "Coma uma fruta devagar. Anote o que mudou."]] },
    tr: { h: "7 günlük şeker detoksu kontrol listen", note: "İşaretlerin yalnızca bu tarayıcıda saklanır.", all: "7 günün hepsi tamam. Gerçek bir sıfırlama.", of: " / 7 gün tamam",
      days: [
        ["1. gün", "Kaynaklarını bul", "Sık yediğin 5 ürünün etiketini oku, eklenmiş şekeri not al."],
        ["2. gün", "İçeceğini değiştir", "Bir şekerli içeceği su, maden suyu ya da şekersiz çayla değiştir."],
        ["3. gün", "Proteinli kahvaltı", "Güne şekerli kahvaltı yerine yumurta, peynir, yoğurt ya da cevizle başla."],
        ["4. gün", "Kriz saatini planla", "Tatlı isteğinin geldiği saati seç ve onun için bir eğer-o zaman planı yaz."],
        ["5. gün", "Elinin altından kaldır", "Tatlıları gözden uzak koy, yerine meyve ve kuruyemiş bırak."],
        ["6. gün", "Bir dalgayı atlat", "İstek gelince 2 dakika yavaş nefes al ya da 15 dakika yürü."],
        ["7. gün", "Farkı fark et", "Bir meyveyi yavaşça ye. Neyin değiştiğini yaz."]] }
  };

  function detoxPlan(root, lang) {
    var L = DETOX[lang] || DETOX.en, days = L.days;
    var KEY = "pipgrove-detox" + (L === DETOX.en ? "" : "-" + lang), done = {};
    try { done = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) {}
    root.appendChild(el("p", "tool-h", L.h));
    var bar = el("div", "prog"), fill = el("i"), lbl = el("p", "tool-sub");
    bar.appendChild(fill); root.append(bar, lbl);
    var list = el("ul", "plan");
    days.forEach(function (d, i) {
      var li = el("li"), id = "dx" + i + Math.random().toString(36).slice(2, 6), cb = el("input"), lab = el("label");
      cb.type = "checkbox"; cb.id = id; cb.checked = !!done[i]; lab.htmlFor = id;
      lab.innerHTML = "<b>" + d[0] + ": " + d[1] + "</b><span>" + d[2] + "</span>";
      cb.onchange = function () { done[i] = cb.checked; try { localStorage.setItem(KEY, JSON.stringify(done)); } catch (e) {} draw(); if (cb.checked) ev("detox_plan"); };
      li.append(cb, lab); list.appendChild(li);
    });
    root.appendChild(list);
    root.appendChild(el("p", "tool-note", L.note));
    function draw() {
      var n = days.filter(function (_, i) { return done[i]; }).length;
      fill.style.width = (n / 7 * 100) + "%";
      lbl.textContent = n === 7 ? L.all : n + L.of;
    }
    draw();
  }

  // "Added or natural?" sorter: tap a food to reveal whether its sugar counts as added (US label / AHA sense).
  function sugarSort(root) {
    var foods = [
      ["Whole apple", 0, "Natural. The sugar is inside the fruit, with fibre and water."],
      ["Plain milk", 0, "Natural. Lactose is milk's own sugar and is not counted as added."],
      ["Strawberry yogurt", 1, "Usually added. Most fruit yogurts have sugar or fruit concentrate added. Check the Added Sugars line."],
      ["Honey in your tea", 1, "Added. Honey, maple syrup and agave count as added sugar when you add them."],
      ["Ketchup", 1, "Added. Ketchup often has about 4 g of added sugar per tablespoon."],
      ["Banana", 0, "Natural. Whole fruit does not count toward added sugar limits."],
      ["100% orange juice", 2, "Grey area. US labels do not list it as added, but the WHO counts juice as free sugar."],
      ["Granola with dates", 1, "Often both. Dates are fruit, but most granolas also add syrup or sugar."]
    ];
    root.appendChild(el("p", "tool-h", "Added or natural? Tap a food"));
    var row = el("div", "chips"), out = el("div", "out"), big = el("p", "big"), used = false;
    out.setAttribute("aria-live", "polite");
    var tags = ["Natural sugar", "Added sugar", "Free sugar (grey area)"], cls = ["good", "bad", "mid"];
    var verdict = el("p", "verdict");
    foods.forEach(function (f, i) {
      var b = el("button", "", f[0]); b.type = "button";
      b.onclick = function () {
        [].forEach.call(row.children, function (c) { c.classList.remove("on"); }); b.classList.add("on");
        big.innerHTML = "<b>" + f[0] + "</b>: " + tags[f[1]];
        verdict.textContent = f[2]; verdict.className = "verdict " + cls[f[1]];
        if (!used) { used = true; ev("sugar_sort"); }
      };
      row.appendChild(b);
    });
    big.textContent = "Pick a food above.";
    out.append(big, verdict); root.append(row, out);
    root.appendChild(el("p", "tool-note", "Based on the US Nutrition Facts label and the WHO definition of free sugars. Always check your own labels."));
  }

  var map = { "sugar-calc": sugarCalc, "drink-cubes": drinkCubes, "detox-plan": detoxPlan, "sugar-sort": sugarSort };
  document.querySelectorAll(".tool[data-tool]").forEach(function (root) {
    var f = map[root.getAttribute("data-tool")];
    if (f) f(root, root.getAttribute("data-lang") || document.documentElement.lang || "en");
  });
})();
