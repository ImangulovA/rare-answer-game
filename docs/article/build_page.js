// Builds a self-contained article page from markdown: KaTeX to MathML (no fonts, no CDN), footnotes, wrapped tables.
// Usage: node build.js <in.md> <out.html> <ru|en> <other-lang-href>
"use strict";
const fs = require("fs");
const katex = require("katex");
const MarkdownIt = require("markdown-it");
const footnote = require("markdown-it-footnote");

const [, , input, output, lang, otherHref] = process.argv;
let src = fs.readFileSync(input, "utf8").replace(/\r\n/g, "\n");

// Pull the title and the italic dateline out of the body; they go into the hero.
const titleMatch = /^# (.+)\n+\*(.+)\*\n/.exec(src);
if (!titleMatch) throw new Error("title or dateline missing");
const [, title, dateline] = titleMatch;
src = src.slice(titleMatch[0].length);

// Math out before markdown, back in after: markdown would eat backslashes and underscores.
const maths = [];
const keep = (tex, display) => {
  maths.push(katex.renderToString(tex, { displayMode: display, output: "mathml", throwOnError: true }));
  return `MATH${maths.length - 1}X`;
};
src = src.replace(/\$\$([\s\S]+?)\$\$/g, (_, tex) => `\n\n<div class="math">${keep(tex, true)}</div>\n\n`);
src = src.replace(/(?<![\\\w])\$([^$\n]+?)\$/g, (_, tex) => keep(tex, false));

const md = new MarkdownIt({ html: true, linkify: false, typographer: false }).use(footnote);
md.renderer.rules.footnote_block_open = () =>
  `<section class="footnotes"><ol class="footnotes-list">\n`;
let html = md.render(src);
// Keep digit groups like "1 000 000" on one line (text only: tags have no digit-space-digit runs).
html = html.replace(/(\d) (?=\d{3}(?!\d))/g, "$1\u00a0");
html = html.replace(/MATH(\d+)X/g, (_, i) => maths[Number(i)]);
html = html.replace(/<table>/g, '<div class="table-wrap"><table>').replace(/<\/table>/g, "</table></div>");
// External links open in a new tab.
html = html.replace(/<a href="(https?:[^"]+)"/g, '<a href="$1" target="_blank" rel="noopener"');

const T = {
  ru: { back: "← Исследования", backShort: "←", other: "Read in English", otherShort: "EN", game: "Играть в Криллионер", desc: "Как игра «Кто хочет стать криллионером?» считала редкость ответов, почему за Килауэа давали 500 000, а за Чимборасо миллион, и что мы поменяли 29 декабря 2026 года." },
  en: { back: "← Research", backShort: "←", other: "Читать по-русски", otherShort: "RU", game: "Play Krillioner", desc: "How the game Who Wants to Be a Krillioner? priced the rarity of answers, why Kilauea paid £500,000 and Chimborazo a million, and what we changed on 29 December 2026." },
}[lang];
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");

const page = `<!DOCTYPE html>
<html lang="${lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>${esc(title)}</title>
<meta name="description" content="${esc(T.desc)}">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(T.desc)}">
<style>
:root{--bg:#fafbfc;--card:#fff;--border:#e4e6ea;--text:#1a1a2e;--muted:#4a5568;--dim:#718096;--accent:#1769d6;--hl:#fff7e0}
@media (prefers-color-scheme:dark){:root{--bg:#0a0e1a;--card:#151d30;--border:#1e293b;--text:#e2e8f0;--muted:#a3b1c6;--dim:#7c8ba1;--accent:#5aa2ff;--hl:#2a2410}}
*{box-sizing:border-box}
body{margin:0;font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.65;font-size:17px}
a{color:var(--accent)}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}
header{border-bottom:1px solid var(--border);padding:28px 0 28px}
.topbar{position:sticky;top:0;z-index:10;background:color-mix(in srgb,var(--bg) 88%,transparent);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border-bottom:1px solid var(--border)}
.nav{display:flex;align-items:center;gap:6px 18px;font-size:14px;min-height:52px;padding-top:6px;padding-bottom:6px}
.nav a{text-decoration:none;white-space:nowrap}
.nav .short{display:none}
@media (max-width:520px){.nav .full{display:none}.nav .short{display:inline}.nav{gap:6px 16px}}
.nav .play{margin-left:auto;background:var(--accent);color:#fff;font-weight:600;padding:7px 14px;border-radius:999px;white-space:nowrap}
@media (prefers-color-scheme:dark){.nav .play{color:#0a0e1a}}
.nav .play:hover{filter:brightness(1.08)}
h1{font-size:clamp(26px,5vw,38px);line-height:1.15;letter-spacing:-.015em;margin:0}
.dateline{color:var(--dim);margin:12px 0 0;font-size:15px}
main{padding:12px 0 64px}
h2{font-size:23px;line-height:1.25;margin:44px 0 12px;letter-spacing:-.01em}
p,ul,ol{margin:0 0 14px}
li{margin:4px 0}
blockquote{margin:0 0 16px;padding:10px 16px;border-left:3px solid var(--accent);background:var(--card);color:var(--muted)}
blockquote p{margin:0}
code{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.86em;background:var(--card);border:1px solid var(--border);border-radius:4px;padding:0 4px;overflow-wrap:anywhere}
.math{overflow-x:auto;overflow-y:hidden;margin:6px 0 16px;padding:6px 0}
math{font-size:1.08em}
p .katex,li .katex{display:inline-block;max-width:100%;overflow-x:auto;overflow-y:hidden;vertical-align:bottom;scrollbar-width:thin}
.table-wrap{overflow-x:auto;margin:0 0 16px;border:1px solid var(--border);border-radius:8px}
table{border-collapse:collapse;width:100%;font-size:14.5px;font-variant-numeric:tabular-nums}
th,td{padding:7px 10px;border-bottom:1px solid var(--border);text-align:left;vertical-align:top}
th{background:var(--card);font-weight:600}
tr:last-child td{border-bottom:0}
sup.footnote-ref{font-size:.7em;line-height:0}
sup.footnote-ref a{text-decoration:none}
.footnotes{font-size:14px;color:var(--muted);border-top:1px solid var(--border);margin-top:8px;padding-top:12px}
.footnotes li{margin:6px 0;overflow-wrap:anywhere}
.footnotes li:target,.footnote-ref a:target{background:var(--hl)}
footer{border-top:1px solid var(--border);color:var(--dim);font-size:13px;padding:22px 0 30px}
</style>
</head>
<body>
<div class="topbar"><nav class="nav wrap"><a href="/research/" aria-label="${T.back}"><span class="full">${T.back}</span><span class="short">${T.backShort}</span></a><a href="${otherHref}" hreflang="${lang === "ru" ? "en" : "ru"}" aria-label="${T.other}"><span class="full">${T.other}</span><span class="short">${T.otherShort}</span></a><a class="play" href="/krillioner">${T.game}</a></nav></div>
<header><div class="wrap">
<h1>${md.renderInline(title)}</h1>
<p class="dateline">${md.renderInline(dateline)}</p>
</div></header>
<main class="wrap">
${html}
</main>
<footer><div class="wrap">Amal Imangulov · 2026 · <a href="/krillioner">imangulov.uk/krillioner</a></div></footer>
</body>
</html>
`;
fs.writeFileSync(output, page);
console.log(`${output}: ${page.length} bytes, ${maths.length} formulas`);
