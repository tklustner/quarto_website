// The About page: the globe and the list of places beside it. The list in about.qmd is the source: data-shapes names
// the shapes of an entry (countries of the map file, or states of us_states.json), and data-link="lon,lat lon,lat"
// joins two points with a dotted line. The globe itself is globe.js.
(async () => {
    const places = [...document.querySelectorAll("#places li")].map(item => ({
        item,
        shapes: item.dataset.shapes.split("|"),
        link: item.dataset.link?.split(" ").map(point => point.split(",").map(Number)),
    }));
    const states = await (await fetch(new URL("us_states.json", GLOBE_DIR))).json();
    const of = name => places.find(p => p.shapes.includes(name));
    const light = place => {
        globe.mark(place ? place.shapes : []);
        for (const p of places) p.item.classList.toggle("lit", p === place);
    };
    // The first shape of an entry is where the work was done; a second one is where the dotted line ends.
    const showTip = (name, event) => {
        const { item, shapes } = of(name), place = item.querySelector("b").textContent;
        siteTip.show(event, name === shapes[0] ? siteTip.line("div", place, item.dataset.years)
            : siteTip.line("div", name, `via ${place}`));
    };

    const hover = matchMedia("(hover: hover)").matches ? ":hover, " : "";
    const globe = await siteGlobe(document.querySelector("#places .globe"), {
        countries: places.flatMap(p => p.shapes).map(name => ({ name })),
        more: states.features,
        link: places.find(p => p.link)?.link,
        home: -34,  // the Atlantic, with the Americas and Africa at its sides (owner, 2026-12-30)
        label: "Globe with each place in the list shaded, and a dotted line from Chicago to Kazakhstan.",
        waits: () => siteTip.pinned() || document.querySelector(`#places li:is(${hover}:focus-visible)`),
        onPoint(name, event) {
            if (!siteTip.pinned()) { if (name) showTip(name, event); else siteTip.hide(); }
            light(name && of(name));
        },
        onPick(name, event) { showTip(name, event); siteTip.pin(); },
    });
    for (const place of places) {
        // The middle of the dotted line, so that both of its ends show
        const middle = place.link && (place.link[0][0] + place.link[1][0]) / 2;
        for (const type of ["mouseenter", "focus"]) place.item.addEventListener(type, () => {
            globe.face(place.shapes, middle); light(place);
        });
        for (const type of ["mouseleave", "blur"]) place.item.addEventListener(type, () => { globe.stopTurn(); light(null); });
    }
})();
