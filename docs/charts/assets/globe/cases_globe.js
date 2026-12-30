// The globe on the Cases page. It reads the cases from the list beside it (build_cases.py writes that list), so a new
// case needs no change here. Map: Natural Earth, 1:110m.
(async () => {
    const HOME = 78;      // longitude in the middle at first: most cases are in view
    const TILT = -14;     // the globe turns left and right only
    const MS_TURN = 600;
    const SPIN = 0.006;   // degrees a millisecond: one slow turn a minute
    const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const base = document.currentScript.src;
    const world = await (await fetch(new URL("countries-110m.json", base))).json();

    const cases = [...document.querySelectorAll("#cases li a")].map(link => ({
        link,
        name: link.querySelector(".case-title").textContent.split(": ")[0],
        category: link.querySelector(".case-category").textContent,
        instrument: link.classList.contains("instrument"),
        countries: link.dataset.countries.split("|"),
    }));
    const land = topojson.merge(world, world.objects.countries.geometries);
    const shapes = topojson.feature(world, world.objects.countries).features
        .map(feature => ({ feature, cases: cases.filter(c => c.countries.includes(feature.properties.name)) }))
        .filter(shape => shape.cases.length);

    const add = (parent, tag, attributes) => {
        const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
        for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
        return parent.appendChild(node);
    };
    const host = document.getElementById("case-globe");
    const svg = add(host, "svg", {
        viewBox: "0 0 440 440", role: "img",
        "aria-label": "Globe with the country of each case shaded. The list beside it holds the same cases.",
    });
    host.prepend(svg);  // above the color key
    const projection = d3.geoOrthographic().translate([220, 220]).scale(216).clipAngle(90);
    const path = d3.geoPath(projection);
    const disc = add(svg, "g", {});  // the round shape alone, without the corners of the drawing
    add(disc, "path", { class: "sea", d: path({ type: "Sphere" }) });
    const ground = add(disc, "path", { class: "land" });
    // An unseen shape with a wide edge sits under each country, so that a small one is easy to point at.
    for (const shape of shapes) shape.target = add(disc, "path", { class: "target" });
    for (const shape of shapes) {
        // A country with a claim case stays blue; its tip shows the color of each case.
        shape.mark = add(disc, "path", { class: shape.cases.every(c => c.instrument) ? "case instrument" : "case" });
    }

    let yaw = -HOME;
    const draw = () => {
        projection.rotate([yaw, TILT]);
        ground.setAttribute("d", path(land));
        for (const { feature, target, mark } of shapes) {
            const d = path(feature) || "";
            target.setAttribute("d", d);
            mark.setAttribute("d", d);
        }
    };
    const light = lit => {
        for (const shape of shapes) shape.mark.classList.toggle("lit", shape.cases.some(c => lit.includes(c)));
        for (const c of cases) c.link.classList.toggle("lit", lit.includes(c));
    };

    const tip = document.body.appendChild(document.getElementById("case-tip"));
    const pinned = () => tip.classList.contains("pinned");
    const hideTip = () => { tip.hidden = true; tip.classList.remove("pinned"); };
    const showTip = (shape, event) => {
        tip.replaceChildren(...shape.cases.map(c => {
            const line = document.createElement("a");
            const category = document.createElement("span");
            line.href = c.link.href;
            line.classList.toggle("instrument", c.instrument);
            category.textContent = `| ${c.category}`;
            line.append(c.name, " ", category);
            return line;
        }));
        tip.hidden = false;
        const right = document.documentElement.clientWidth - tip.offsetWidth - 12;
        tip.style.left = `${Math.max(8, Math.min(event.pageX + 14, right))}px`;
        tip.style.top = `${event.pageY + 16}px`;
    };

    let aim = null;  // the turn toward a case, while it runs
    const face = c => {
        const features = shapes.filter(s => s.cases.includes(c)).map(s => s.feature);
        const goal = -d3.geoCentroid({ type: "FeatureCollection", features })[0];
        if (still) { yaw = goal; draw(); return; }
        aim = { from: yaw, by: ((goal - yaw) % 360 + 540) % 360 - 180, start: performance.now() };
    };

    let drag = null, dragged = false;
    disc.addEventListener("pointerdown", event => { drag = { x: event.clientX, yaw }; dragged = false; aim = null; });
    addEventListener("pointermove", event => {
        if (!drag) return;
        const dx = event.clientX - drag.x;
        if (Math.abs(dx) > 4) dragged = true;
        if (dragged) { hideTip(); yaw = drag.yaw + dx * 0.35; draw(); }
    });
    for (const type of ["pointerup", "pointercancel"]) addEventListener(type, () => { drag = null; });

    for (const shape of shapes) {
        shape.target.addEventListener("pointermove", event => {
            if (pinned() || drag) return;
            showTip(shape, event);
            light(shape.cases);
        });
        shape.target.addEventListener("pointerleave", () => { if (!pinned()) hideTip(); light([]); });
        // One case: a click opens it. Several cases, or a touch screen: the tip stays, and its lines are links.
        shape.target.addEventListener("click", event => {
            if (dragged) return;
            if (shape.cases.length === 1 && event.pointerType !== "touch") { location.href = shape.cases[0].link.href; return; }
            showTip(shape, event);
            tip.classList.add("pinned");
        });
    }
    addEventListener("pointerdown", event => { if (!event.target.closest("#case-tip, #case-globe .target")) hideTip(); });
    addEventListener("keydown", event => { if (event.key === "Escape") hideTip(); });
    for (const c of cases) {
        for (const type of ["mouseenter", "focus"]) c.link.addEventListener(type, () => { face(c); light([c]); });
        for (const type of ["mouseleave", "blur"]) c.link.addEventListener(type, () => { aim = null; light([]); });
    }
    draw();

    // The globe turns slowly, and waits while the reader is on it, drags it, is on a title or has a tip open. A touch
    // screen keeps :hover after the finger leaves, so there only the drag and the tip count.
    const hover = matchMedia("(hover: hover)").matches ? ":hover, " : "";
    const waits = () => drag || pinned() || (hover && disc.matches(":hover"))
        || document.querySelector(`#cases li a:is(${hover}:focus-visible)`);
    let last = performance.now();
    const step = now => {
        const passed = Math.min(100, Math.max(0, now - last));  // no jump when a hidden tab comes back
        last = now;
        if (aim) {
            const t = Math.min(1, Math.max(0, (now - aim.start) / MS_TURN));
            yaw = aim.from + aim.by * (1 - (1 - t) ** 3);
            if (t === 1) aim = null;
            draw();
        } else if (!waits()) {
            yaw -= passed * SPIN;
            draw();
        }
        requestAnimationFrame(step);
    };
    if (!still) requestAnimationFrame(step);
})();
