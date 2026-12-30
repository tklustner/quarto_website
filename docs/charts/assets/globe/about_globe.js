// The About page: the globe alone, with the countries the owner worked in or for. The unseen list in about.qmd is the
// source: each entry names its country of the map file, and its text is the tip. The globe itself is globe.js.
(async () => {
    const entries = new Map([...document.querySelectorAll("#places li[data-country]")].map(item => [item.dataset.country, item]));
    const showTip = (name, event) =>
        siteTip.show(event, ...[...entries.get(name).children].map(part => part.cloneNode(true)));

    const globe = await siteGlobe(document.querySelector("#places .globe"), {
        countries: [...entries.keys()].map(name => ({ name })),
        link: [[-87.63, 41.88], [67, 48]],  // Chicago to Kazakhstan: work done in one place for another
        home: -34,  // the Atlantic, with the Americas and Africa at its sides (owner, 2026-12-30)
        label: "Globe with the countries of the list shaded, and a dotted line from Chicago to Kazakhstan.",
        waits: () => siteTip.pinned(),
        onPoint(name, event) {
            if (!siteTip.pinned()) { if (name) showTip(name, event); else siteTip.hide(); }
            globe.mark(name ? [name] : []);
        },
        onPick(name, event) { showTip(name, event); siteTip.pin(); },
    });
})();
