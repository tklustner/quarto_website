// The Cases page: the globe and the list beside it. build_cases.py writes the list, and this script reads the cases
// from it, so a new case needs no change here. The globe itself is globe.js.
(async () => {
    const cases = [...document.querySelectorAll("#cases li a")].map(link => ({
        link,
        name: link.querySelector(".case-title").textContent.split(": ")[0],
        category: link.querySelector(".case-category").textContent,
        instrument: link.classList.contains("instrument"),
        countries: link.dataset.countries.split("|"),
    }));
    const of = name => cases.filter(c => c.countries.includes(name));
    const underline = lit => { for (const c of cases) c.link.classList.toggle("lit", lit.includes(c)); };
    const showTip = (name, event) => siteTip.show(event, ...of(name).map(c => {
        const line = siteTip.line("a", c.name, c.category);
        line.href = c.link.href;
        line.classList.toggle("instrument", c.instrument);
        return line;
    }));

    const hover = matchMedia("(hover: hover)").matches ? ":hover, " : "";
    const globe = await siteGlobe(document.querySelector("#cases .globe"), {
        // A country with a claim case stays blue; its tip shows the color of each case.
        countries: [...new Set(cases.flatMap(c => c.countries))].map(name => ({ name, instrument: of(name).every(c => c.instrument) })),
        waits: () => siteTip.pinned() || document.querySelector(`#cases li a:is(${hover}:focus-visible)`),
        onPoint(name, event) {
            if (!siteTip.pinned()) { if (name) showTip(name, event); else siteTip.hide(); }
            globe.mark(name ? [name] : []);
            underline(name ? of(name) : []);
        },
        // One case: a click opens it. Several cases, or a touch screen: the tip stays, and its lines are links.
        onPick(name, event) {
            const found = of(name);
            if (found.length === 1 && event.pointerType !== "touch") { location.href = found[0].link.href; return; }
            showTip(name, event);
            siteTip.pin();
        },
    });
    for (const c of cases) {
        for (const type of ["mouseenter", "focus"]) c.link.addEventListener(type, () => {
            globe.face(c.countries); globe.mark(c.countries); underline([c]);
        });
        for (const type of ["mouseleave", "blur"]) c.link.addEventListener(type, () => {
            globe.stopTurn(); globe.mark([]); underline([]);
        });
    }
})();
