// The turning globe of the Cases, Data Visualizations and About pages. Each page's own script (cases_globe.js,
// charts_globe.js, about_globe.js) says which countries to shade and what a country does. Map: Natural Earth, 1:110m.
const GLOBE_DIR = new URL(".", document.currentScript.src);
const STILL = matchMedia("(prefers-reduced-motion: reduce)").matches;

// host: the element that takes the drawing, above its color key.
// countries: [{ name, instrument }], names as in the map file.
// onPoint(name, event): the reader points at a country; name is null when they leave it.
// onPick(name, event): a click or a tap. waits(): true while something outside the globe holds it still.
// The rest is for the About page. more: features to shade beside the countries of the map file. link: [from, to], two
// points joined by a dotted line. home and tilt: the view at first. label: the text for a screen reader.
async function siteGlobe(host, { countries, onPoint, onPick, waits, more = [], link, home, tilt = -14,
    label = "Globe with the country of each case shaded. The list on this page holds the same cases." }) {
    // Longitude in the middle at first: the Pacific, so that the turn brings in the Americas, Africa and Asia (owner,
    // 2026-12-30). A globe that never turns starts over Asia, where most cases are in view.
    const HOME = home ?? (STILL ? 78 : -130);
    const TILT = tilt;    // the globe turns left and right only
    const MS_TURN = 600;
    const SPIN = 0.006;   // degrees a millisecond: one slow turn a minute
    const world = await (await fetch(new URL("countries-110m.json", GLOBE_DIR))).json();
    const land = topojson.merge(world, world.objects.countries.geometries);
    const shapes = [...topojson.feature(world, world.objects.countries).features, ...more].flatMap(feature => {
        const country = countries.find(c => c.name === feature.properties.name);
        return country ? [{ feature, ...country }] : [];
    });

    const add = (parent, tag, attributes) => {
        const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
        for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
        return parent.appendChild(node);
    };
    const svg = add(host, "svg", {
        viewBox: "0 0 440 440", role: "img",
        "aria-label": label,
    });
    host.prepend(svg);
    const projection = d3.geoOrthographic().translate([220, 220]).scale(216).clipAngle(90);
    const path = d3.geoPath(projection);
    const disc = add(svg, "g", {});  // the round shape alone, without the corners of the drawing
    add(disc, "path", { class: "sea", d: path({ type: "Sphere" }) });
    const ground = add(disc, "path", { class: "land" });
    // An unseen shape with a wide edge sits under each country, so that a small one is easy to point at.
    for (const shape of shapes) shape.target = add(disc, "path", { class: "target" });
    for (const shape of shapes) shape.mark = add(disc, "path", { class: shape.instrument ? "case instrument" : "case" });
    const line = link && add(disc, "path", { class: "link" });

    let yaw = -HOME;
    let aim = null;  // the turn toward a country, while it runs
    let drag = null, dragged = false;
    const draw = () => {
        projection.rotate([yaw, TILT]);
        ground.setAttribute("d", path(land));
        for (const { feature, target, mark } of shapes) {
            const d = path(feature) || "";
            target.setAttribute("d", d);
            mark.setAttribute("d", d);
        }
        if (line) line.setAttribute("d", path({ type: "LineString", coordinates: link }) || "");
    };

    disc.addEventListener("pointerdown", event => { drag = { x: event.clientX, yaw }; dragged = false; aim = null; });
    addEventListener("pointermove", event => {
        if (!drag) return;
        const dx = event.clientX - drag.x;
        if (!dragged && Math.abs(dx) > 4) { dragged = true; onPoint(null, event); }
        if (dragged) { yaw = drag.yaw + dx * 0.35; draw(); }
    });
    for (const type of ["pointerup", "pointercancel"]) addEventListener(type, () => { drag = null; });
    for (const { name, target } of shapes) {
        target.addEventListener("pointermove", event => { if (!drag) onPoint(name, event); });
        target.addEventListener("pointerleave", event => onPoint(null, event));
        target.addEventListener("click", event => { if (!dragged) onPick(name, event); });
    }

    // The globe turns slowly, and waits while the reader is on it or drags it, or the page asks. A touch screen keeps
    // :hover after the finger leaves, so there only the drag and the page count.
    const mouse = matchMedia("(hover: hover)").matches;
    let last = performance.now();
    const step = now => {
        const passed = Math.min(100, Math.max(0, now - last));  // no jump when a hidden tab comes back
        last = now;
        if (aim) {
            const t = Math.min(1, Math.max(0, (now - aim.start) / MS_TURN));
            yaw = aim.from + aim.by * (1 - (1 - t) ** 3);
            if (t === 1) aim = null;
            draw();
        } else if (!drag && !(mouse && disc.matches(":hover")) && !waits()) {
            yaw -= passed * SPIN;
            draw();
        }
        requestAnimationFrame(step);
    };
    draw();
    if (!STILL) requestAnimationFrame(step);

    return {
        // Turn to these countries, or to the longitude `to`.
        face(names, to) {
            const features = shapes.filter(s => names.includes(s.name)).map(s => s.feature);
            const goal = -(to ?? d3.geoCentroid({ type: "FeatureCollection", features })[0]);
            const by = ((goal - yaw) % 360 + 540) % 360 - 180;
            if (STILL) { yaw += by; draw(); } else aim = { from: yaw, by, start: performance.now() };
        },
        // Color these countries as selected and fade the others; an empty list clears it.
        mark(names) {
            for (const { name, mark } of shapes) {
                mark.classList.toggle("lit", names.includes(name));
                mark.classList.toggle("off", names.length > 0 && !names.includes(name));
            }
        },
        stopTurn() { aim = null; },
    };
}

// The small box beside the pointer.
const siteTip = (() => {
    const box = document.createElement("div");
    box.id = "globe-tip";
    box.hidden = true;
    document.body.append(box);
    const tip = {
        show(event, ...content) {
            box.replaceChildren(...content);
            box.hidden = false;
            const right = document.documentElement.clientWidth - box.offsetWidth - 12;
            box.style.left = `${Math.max(8, Math.min(event.pageX + 14, right))}px`;
            box.style.top = `${event.pageY + 16}px`;
        },
        hide() { box.hidden = true; box.classList.remove("pinned"); },
        pin() { box.classList.add("pinned"); },
        pinned: () => box.classList.contains("pinned"),
        // "name | detail", the detail in the lighter color
        line(tag, name, detail) {
            const node = document.createElement(tag), end = document.createElement("span");
            end.textContent = `| ${detail}`;
            node.append(name, " ", end);
            return node;
        },
    };
    addEventListener("pointerdown", event => { if (!event.target.closest("#globe-tip, .globe .target")) tip.hide(); });
    addEventListener("keydown", event => { if (event.key === "Escape") tip.hide(); });
    return tip;
})();
