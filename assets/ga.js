// Google Analytics 4 for pipgrove.com. Loaded async right away (it never blocks the first view),
// so quick visits from Pinterest or Google are counted too.
(function () {
  var ID = "G-LD9KCGX48E";
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag("js", new Date());
  gtag("config", ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
  var s = document.createElement("script");
  s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
  document.head.appendChild(s);

  // Where did this visit come from? Kept for the session so later pages keep the label.
  var ch = "";
  try { ch = sessionStorage.getItem("pg_ch") || ""; } catch (e) {}
  if (!ch) {
    var q = new URLSearchParams(location.search), src = (q.get("utm_source") || "").toLowerCase(), ref = "";
    try { ref = document.referrer ? new URL(document.referrer).hostname : ""; } catch (e) {}
    if (ref.indexOf("pipgrove.com") !== -1) ref = "";
    var pick = function (v) {
      if (/pinterest|pin\.it/.test(v)) return "pinterest";
      if (/google\./.test(v) || v === "google") return "google";
      if (/bing|duckduckgo|yahoo|yandex|ecosia|brave/.test(v)) return "search";
      if (/tiktok/.test(v)) return "tiktok";
      if (/instagram/.test(v)) return "instagram";
      if (/facebook|fb\./.test(v)) return "facebook";
      if (/reddit/.test(v)) return "reddit";
      if (/youtube|youtu\.be/.test(v)) return "youtube";
      if (/chatgpt|openai|perplexity|claude|gemini|copilot/.test(v)) return "ai";
      return v ? "other" : "";
    };
    ch = pick(src) || pick(ref) || "direct";
    try { sessionStorage.setItem("pg_ch", ch); } catch (e) {}
  }
  var android = /android/i.test(navigator.userAgent);

  // Label store links with the channel: App Store ct=pinterest-blog, Play utm_campaign=pinterest.
  // Direct visits keep their original labels (the home page and bio links use their own ct values).
  function label() {
    var links = document.querySelectorAll('a[href*="apps.apple.com"], a[href*="play.google.com"], a[data-play]');
    for (var i = 0; i < links.length; i++) {
      var a = links[i];
      if (android && a.dataset.play) a.href = a.dataset.play.replace(/&amp;/g, "&");
      if (ch === "direct") continue;
      try {
        var u = new URL(a.href);
        if (u.hostname === "apps.apple.com") {
          var ct = u.searchParams.get("ct") || "web";
          if (ct.indexOf(ch + "-") !== 0) u.searchParams.set("ct", (ch + "-" + ct).slice(0, 40));
        } else if (u.hostname === "play.google.com") {
          u.searchParams.set("utm_campaign", ch);
        }
        a.href = u.toString();
      } catch (e) {}
    }
    if (android) document.documentElement.classList.add("is-android");
    else if (/iphone|ipad|ipod/i.test(navigator.userAgent)) document.documentElement.classList.add("is-ios");
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", label); else label();

  // Store taps are the main conversion
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href*="apps.apple.com"], a[href*="play.google.com"]');
    if (!a) return;
    var play = a.href.indexOf("play.google.com") !== -1;
    gtag("event", play ? "play_store_click" : "app_store_click", {
      link_location: a.dataset.loc || a.className || "link", page_path: location.pathname, channel: ch, transport_type: "beacon"
    });
  }, true);

  // Blog: slim app bar on phones once 40% of the article is read; closing it hides it for the visit.
  function bar() {
    var b = document.querySelector("[data-appbar]");
    if (!b || window.innerWidth > 820) return;
    try { if (sessionStorage.getItem("pg_bar") === "x") return; } catch (e) {}
    var art = document.querySelector(".prose") || document.body, shown = false;
    function check() {
      var r = art.getBoundingClientRect(), read = (window.innerHeight - r.top) / Math.max(r.height, 1);
      if (!shown && read >= 0.4) {
        shown = true; b.hidden = false; requestAnimationFrame(function () { b.classList.add("on"); }); removeEventListener("scroll", check);
        gtag("event", "appbar_view", { page_path: location.pathname, channel: ch });
      }
    }
    // Hide the bar while the end-of-article app card is on screen, so only one prompt shows at a time
    var cta = document.querySelector(".post > .cta");
    if (cta && "IntersectionObserver" in window) {
      new IntersectionObserver(function (es) {
        if (!shown || b.hidden) return;
        b.classList.toggle("on", !es[0].isIntersecting);
      }).observe(cta);
    }
    addEventListener("scroll", check, { passive: true });
    b.querySelector("button").addEventListener("click", function () {
      b.classList.remove("on"); setTimeout(function () { b.hidden = true; }, 400);
      try { sessionStorage.setItem("pg_bar", "x"); } catch (e) {}
      gtag("event", "appbar_close", { page_path: location.pathname, channel: ch });
    });
    check();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bar); else bar();
})();
