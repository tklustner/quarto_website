// The Cases and Data Visualizations pages: a reel of small figures above the globe. build_cases.py and build_charts.py
// write the reels. A card on Cases is a link to the case. On Data Visualizations the full entries stay in the page,
// unseen, and one of them opens when the reader picks its small figure.
(async () => {
    const root = document.querySelector("#cases, #viz");
    const reel = root.querySelector(".reel-strip");
    const note = root.querySelector(".globe-note");
    const figures = [...reel.children].map(card => ({
        card, countries: card.dataset.countries.split("|"), instrument: card.classList.contains("instrument"),
    }));
    const of = name => figures.filter(f => f.countries.includes(name));
    const full = name => name.replace(/Rep\.$/, "Republic");
    const glide = STILL ? "instant" : "smooth";

    // One figure, large (Data Visualizations)
    const dialog = root.querySelector("dialog");
    const open = card => {
        const image = document.querySelector(`main section img[src$="/${card.dataset.image}"]`);
        const text = image.closest("p").previousElementSibling.cloneNode(true);
        const copy = image.cloneNode();
        copy.loading = "eager";
        dialog.querySelector(".figure").replaceChildren(text, copy);
        dialog.showModal();
    };
    dialog?.addEventListener("click", event => {
        if (event.target === dialog || event.target.closest("img, .close")) dialog.close();
    });

    // The arrows at the ends of the reel
    const [back, on] = root.querySelectorAll(".arrow");
    const ends = () => {
        back.hidden = reel.scrollLeft < 4;
        on.hidden = reel.scrollLeft + reel.clientWidth > reel.scrollWidth - 4;
    };
    reel.addEventListener("scroll", ends);
    new ResizeObserver(ends).observe(reel);
    for (const [arrow, way] of [[back, -1], [on, 1]]) {
        arrow.addEventListener("click", () => reel.scrollBy({ left: way * reel.clientWidth * 0.8, behavior: glide }));
    }

    // No scroll bar (owner, 2026-12-30): the arrows, a sideways swipe or the wheel move the reel. At either end the wheel
    // scrolls the page again.
    reel.addEventListener("wheel", event => {
        if (Math.abs(event.deltaX) >= Math.abs(event.deltaY)) return;  // the browser handles a sideways swipe
        if (event.deltaY < 0 ? back.hidden : on.hidden) return;
        event.preventDefault();
        reel.scrollLeft += event.deltaY * (event.deltaMode === WheelEvent.DOM_DELTA_LINE ? 16 : 1);
    }, { passive: false });

    // The reel holds the figures of one country while the reader points at it, or after a click until "Show all".
    let chosen = null, pointed = null, wait = 0, place = 0;
    const gather = name => {
        const whole = figures.every(f => !f.card.hidden);
        if (whole && name) {
            place = reel.scrollLeft;
            reel.style.minHeight = `${reel.getBoundingClientRect().height}px`;  // shorter cards must not move the globe under the pointer
        }
        for (const f of figures) f.card.hidden = name !== null && !f.countries.includes(name);
        if (!name) reel.style.minHeight = "";
        reel.scrollLeft = name ? 0 : place;
        ends();
    };
    const paint = () => {
        const name = pointed || chosen;
        globe.mark(name ? [name] : []);
        note.hidden = chosen === null;
        if (chosen) note.firstElementChild.textContent = `${full(chosen)} | ${of(chosen).length} of ${figures.length}`;
    };
    const choose = name => {
        chosen = name;
        if (name) globe.face([name]);
        clearTimeout(wait);
        gather(name);
        paint();
    };
    note.querySelector("button").addEventListener("click", () => choose(null));

    const hover = matchMedia("(hover: hover)").matches ? ":hover, " : "";
    const globe = await siteGlobe(root.querySelector(".globe"), {
        countries: [...new Set(figures.flatMap(f => f.countries))].map(name => ({ name, instrument: of(name).every(f => f.instrument) })),
        waits: () => chosen || dialog?.open || reel.querySelector(`${hover}:focus-visible`),
        onPoint(name, event) {
            const count = name && of(name).length;
            if (name) siteTip.show(event, siteTip.line("div", full(name), `${count} ${root.dataset.noun}${count === 1 ? "" : "s"}`));
            else siteTip.hide();
            if (name === pointed) return;
            pointed = name;
            paint();
            clearTimeout(wait);
            wait = setTimeout(() => gather(name || chosen), 150);  // so that a sweep does not shake the reel
        },
        onPick(name) { choose(chosen === name ? null : name); },
    });
    for (const { card, countries } of figures) {
        if (dialog) card.addEventListener("click", () => open(card));
        for (const type of ["mouseenter", "focus"]) card.addEventListener(type, () => { globe.face(countries); globe.mark(countries); });
        for (const type of ["mouseleave", "blur"]) card.addEventListener(type, () => { globe.stopTurn(); paint(); });
    }
    ends();
})();
