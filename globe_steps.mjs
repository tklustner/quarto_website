// Real mouse steps for the three globe pages: About, Cases and Data Visualizations (2026-12-30). Internal, not a site file.
//
//   node ../claude_skills/tools/page_check.mjs docs about.html papers/index.html charts/index.html --steps globe_steps.mjs
//
// Run it after a change to a globe script, a reel, the tip, their styles, or the list in about.qmd. What it expects comes
// from the page itself, so a new place, case or figure needs no change here. Any other page passes with no step.
//   About: the page does not scroll, and pointing at each country shows its entry from the unseen list, with no pipe.
//   Reels: every small figure loads; the arrow moves the reel; pointing at a country gathers its cards; a click keeps
//   them until "Show all"; a click on a card opens the case or the figure.
// A country is aimed at by a point inside its shape, never the middle of its box: the box of the United States holds
// Alaska, and its middle is in Canada.

const INSIDE = after => `(() => { const all = [...document.querySelectorAll(".globe .target")];
  for (let i = ${after}; i < all.length; i++) { const r = all[i].getBoundingClientRect();
    if (r.width) for (let y = r.y; y < r.bottom; y += 2) for (let x = r.x; x < r.right; x += 2)
      if ([[0, 0], [3, 0], [-3, 0], [0, 3], [0, -3]].every(([a, b]) => document.elementFromPoint(x + a, y + b) === all[i])) return [i, x, y]; }
  return null; })()`;

export default async ({ ev, click, cmd, wait, shot, check }) => {
  const mouse = (type, x, y, more = {}) => cmd("Input.dispatchMouseEvent", { type, x, y, ...more });
  const press = { button: "left", clickCount: 1 };
  await wait(1000);

  if (await ev(`!!document.querySelector("#places")`)) {
    check(await ev(`document.documentElement.scrollHeight <= innerHeight`), "the page fits the window with no scroll");
    const want = await ev(`[...document.querySelectorAll("#places li[data-country]")].map(e => [...e.children].map(c => c.textContent).join(""))`);
    const seen = new Set();
    for (let turn = 0; turn < 7 && seen.size < want.length; turn++) {
      for (let at = await ev(INSIDE(0)); at; at = await ev(INSIDE(at[0] + 1))) {
        await mouse("mouseMoved", at[1], at[2]);
        await wait(150);
        const tip = await ev(`(e => e && !e.hidden ? e.textContent : "")(document.querySelector("#globe-tip"))`);
        if (!seen.has(tip) && seen.size === 0) await shot("tip");
        seen.add(tip);
      }
      // drag the globe about 60 degrees, to bring the far side in
      const [x, y] = await ev(`(r => [r.x + r.width * 0.25, r.y + r.height * 0.8])(document.querySelector(".globe svg").getBoundingClientRect())`);
      await mouse("mousePressed", x, y, press);
      await mouse("mouseMoved", x + 170, y, { button: "left", buttons: 1 });
      await mouse("mouseReleased", x + 170, y, press);
    }
    for (const text of want) check(seen.has(text), "no tip reads: " + text);
    check(![...seen].some(text => text.includes("|")), "a tip holds a pipe");
  }

  if (await ev(`!!document.querySelector(".reel-strip")`)) {
    const total = await ev(`document.querySelectorAll(".reel-strip > *").length`);
    const shown = () => ev(`document.querySelectorAll(".reel-strip > :not([hidden])").length`);
    await ev(`(async () => { const all = [...document.querySelectorAll(".reel-strip img")]; for (const i of all) i.loading = "eager";
      await Promise.all(all.map(i => i.decode().catch(() => 0))); })()`);
    check(await ev(`[...document.querySelectorAll(".reel-strip img")].every(i => i.naturalWidth > 0)`), "a small figure does not load");
    await shot("reel");
    await click(".arrow[aria-label^=More]");
    await wait(900);
    check(await ev(`document.querySelector(".reel-strip").scrollLeft > 50`), "the arrow does not move the reel");
    const at = await ev(INSIDE(0));
    check(at, "no country is in view");
    if (at) {
      await mouse("mouseMoved", at[1], at[2]);
      await wait(450);
      const tip = await ev(`document.querySelector("#globe-tip").textContent`), n = await shown();
      check(n < total && tip.includes(`| ${n} `), `pointing at a country: the tip reads "${tip}", the reel holds ${n} of ${total}`);
      for (const type of ["mousePressed", "mouseReleased"]) await mouse(type, at[1], at[2], press);
      await wait(800);
      await shot("chosen");
      check(await ev(`!document.querySelector(".globe-note").hidden`), "a click does not keep the country");
      await click(".globe-note button");
      check(await shown() === total, "Show all does not bring back every card");
    }
    await ev(`document.querySelector(".reel-strip").scrollLeft = 0`);
    await wait(200);
    const link = await ev(`document.querySelector(".reel-strip > a")?.href ?? null`);
    await click(".reel-strip > *");
    await wait(link ? 1000 : 300);
    if (link) check(await ev(`location.href`) === link, "a click on a card does not open the case");
    else check(await ev(`document.querySelector("dialog").open`), "a click on a card does not open the figure");
  }
};
