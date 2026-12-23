// node tools/checktex.js <site> : every formula on every page and in every data file must render in KaTeX.
const fs = require("fs"), path = require("path"), site = process.argv[2], K = require(path.resolve(site, "app/vendor/katex.min.js")); let n = 0, bad = new Map();
const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(d + "/" + e.name) : [d + "/" + e.name]);
const test = (t, f) => { for (const m of t.matchAll(/(?<!\\)\$\$([\s\S]+?)\$\$|(?<![\\$])\$([^$\n]+?)\$/g)) { const s = m[1] || m[2]; n++; try { K.renderToString(s, { throwOnError: true, strict: "ignore" }); } catch (e) { bad.set(s.slice(0, 140), f + " :: " + e.message.slice(0, 90)); } } };
const deep = (o, f) => typeof o === "string" ? test(o, f) : o && typeof o === "object" ? Object.values(o).forEach(x => deep(x, f)) : 0;
for (const f of walk(site + "/v")) { if (f.includes("_Scripts")) continue; if (f.endsWith(".md")) test(fs.readFileSync(f, "utf8"), f); else if (f.endsWith(".json")) deep(JSON.parse(fs.readFileSync(f, "utf8")), f); }
console.log(n, "formulae,", bad.size, "bad"); [...bad].slice(0, 25).forEach(b => console.log(b.join("\n   ")));
