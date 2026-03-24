erarchy Diagram Test

This file tests the 4-level hierarchy color system using **alpha-transparent container fills**
to achieve automatic bi-directional hierarchy across all rendering targets:
VS Code (light/dark), Prince PDF, and GitHub (light/dark).

In light mode, containers step from near-white (outer) to medium (inner) — progressively darker.
In dark mode, containers step from near-black (outer) to medium (inner) — progressively lighter.

## Color Palette Reference

| Level | Role | Fill | Stroke | Alpha |
|-------|------|------|--------|-------|
| L1 | Outermost container | `#5888a833` | `#3c6c904D` | 20% / 30% |
| L2 | Section container | `#5888a866` | `#3c6c908C` | 40% / 55% |
| L3 | Module container | `#5888a8A6` | `#3c6c90CC` | 65% / 80% |
| L4 (blue) | Standard nodes | `#5888a8` | `#3c6c90` | 100% |
| L4 (green) | Service nodes | `#58a888` | `#3c906c` | 100% |
| L4 (orange) | Async nodes | `#c49858` | `#a87c3c` | 100% |
| L4 (purple) | Auth nodes | `#8a78a8` | `#6e5c90` | 100% |

## 4-Level Hierarchy — Platform Architecture

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily': 'Arial, sans-serif', 'fontSize': '13px', 'fontWeight': 'normal'}}}%%
graph TD
    subgraph L1["Platform Infrastructure"]
        subgraph L2_fe["Frontend Cluster"]
            subgraph L3_ui["UI Module"]
                N_dash["Dashboard"]
                N_auth_page["Auth Page"]
            end
            subgraph L3_assets["Asset Module"]
                N_cdn["CDN Server"]
            end
        end
        subgraph L2_be["Backend Cluster"]
            subgraph L3_api["API Module"]
                N_rest["REST Gateway"]
                N_gql["GraphQL Engine"]
            end
            subgraph L3_work["Worker Module"]
                N_queue["Task Queue"]
                N_sched["Scheduler"]
            end
        end
        subgraph L2_data["Data Cluster"]
            subgraph L3_cache["Cache Layer"]
                N_redis["Redis Cache"]
            end
            subgraph L3_store["Persistence Layer"]
                N_pg["PostgreSQL"]
                N_obj["Object Store"]
            end
        end
    end

    N_dash -->|HTTP requests| N_rest
    N_auth_page -->|auth tokens| N_gql
    N_cdn -.->|serves assets| N_dash
    N_rest -->|queries| N_pg
    N_gql -->|reads cache| N_redis
    N_rest -->|enqueues jobs| N_queue
    N_queue -->|scheduled by| N_sched
    N_sched -->|writes results| N_obj
    N_redis -.->|cache miss| N_pg

    style L1 fill:#5888a833,stroke:#3c6c904D,stroke-width:2px
    style L2_fe fill:#5888a866,stroke:#3c6c908C,stroke-width:2px
    style L2_be fill:#5888a866,stroke:#3c6c908C,stroke-width:2px
    style L2_data fill:#5888a866,stroke:#3c6c908C,stroke-width:2px
    style L3_ui fill:#5888a8A6,stroke:#3c6c90CC,stroke-width:2px
    style L3_assets fill:#5888a8A6,stroke:#3c6c90CC,stroke-width:2px
    style L3_api fill:#5888a8A6,stroke:#3c6c90CC,stroke-width:2px
    style L3_work fill:#5888a8A6,stroke:#3c6c90CC,stroke-width:2px
    style L3_cache fill:#5888a8A6,stroke:#3c6c90CC,stroke-width:2px
    style L3_store fill:#5888a8A6,stroke:#3c6c90CC,stroke-width:2px

    classDef L4_blue fill:#5888a8,stroke:#3c6c90,stroke-width:2px
    classDef L4_green fill:#58a888,stroke:#3c906c,stroke-width:2px
    classDef L4_orange fill:#c49858,stroke:#a87c3c,stroke-width:2px
    classDef L4_purple fill:#8a78a8,stroke:#6e5c90,stroke-width:2px

    class N_dash,N_cdn,N_pg,N_obj L4_blue
    class N_rest,N_gql L4_green
    class N_queue,N_sched L4_orange
    class N_auth_page,N_redis L4_purple

    linkStyle 0 stroke:#4a90d9,stroke-width:2px
    linkStyle 1 stroke:#8a78a8,stroke-width:2px
    linkStyle 2 stroke:#8a8a8a,stroke-width:1px,stroke-dasharray:5 5
    linkStyle 3 stroke:#4a90d9,stroke-width:2px
    linkStyle 4 stroke:#4a90d9,stroke-width:2px
    linkStyle 5 stroke:#c49858,stroke-width:2px
    linkStyle 6 stroke:#c49858,stroke-width:2px
    linkStyle 7 stroke:#c49858,stroke-width:2px
    linkStyle 8 stroke:#d06050,stroke-width:2px,stroke-dasharray:5 5
```

## Verification Checklist

Open this file in each target and verify:

### All Modes

- [ ] All 4 hierarchy levels are visually distinct
- [ ] Subgraph titles ("Platform Infrastructure", "Frontend Cluster", etc.) are readable
- [ ] Node labels are fully visible (no text cutoff)
- [ ] Edge labels ("HTTP requests", "auth tokens", etc.) are readable
- [ ] Solid edges are clearly solid, dashed edges are clearly dashed
- [ ] The 4 node color variants (blue, green, orange, purple) are distinguishable
- [ ] Nested subgraph borders don't overlap or merge visually

### Light Mode (VS Code GitHub Light, GitHub Light, Prince PDF)

- [ ] L1 container appears as a subtle near-white wash
- [ ] Each deeper level appears progressively darker / more saturated
- [ ] L4 nodes are the most prominent elements
- [ ] Node text is readable against all fill colors
- [ ] Edge labels have sufficient contrast

### Dark Mode (VS Code GitHub Dark, GitHub Dark)

- [ ] L1 container appears as a subtle near-black wash
- [ ] Each deeper level appears progressively lighter
- [ ] L4 nodes are the most prominent elements
- [ ] Node text is readable against all fill colors
- [ ] Dashed and dotted edges are visible

## Color Contrast Evaluation

Run this to verify all palette colors have sufficient contrast against both light and dark backgrounds:

```python
"""Evaluate hierarchy palette: alpha-composited effective colors on light/dark backgrounds."""


def hex_to_rgb(h: str) -> tuple:
    """Parse #RRGGBB to (r, g, b) ints."""
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def hex_to_rgba(h: str) -> tuple:
    """Parse #RRGGBB or #RRGGBBAA to (r, g, b, alpha 0.0-1.0)."""
    h = h.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    a = int(h[6:8], 16) / 255.0 if len(h) == 8 else 1.0
    return r, g, b, a


def composite(fg_rgba: tuple, bg_rgb: tuple) -> tuple:
    """Alpha-composite foreground over background."""
    r, g, b, a = fg_rgba
    br, bg, bb = bg_rgb
    return (round(r * a + br * (1 - a)), round(g * a + bg * (1 - a)), round(b * a + bb * (1 - a)))


def rgb_to_hex(rgb: tuple) -> str:
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"


def relative_luminance(rgb: tuple) -> float:
    """WCAG 2.1 relative luminance."""
    channels = []
    for c in rgb:
        v = c / 255.0
        channels.append(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(rgb1: tuple, rgb2: tuple) -> float:
    l1, l2 = relative_luminance(rgb1), relative_luminance(rgb2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


LIGHT_BG = hex_to_rgb("#ffffff")
DARK_BG = hex_to_rgb("#0d1117")

hierarchy = {
    "L1 container": {"fill": "#5888a833", "stroke": "#3c6c904D"},
    "L2 container": {"fill": "#5888a866", "stroke": "#3c6c908C"},
    "L3 container": {"fill": "#5888a8A6", "stroke": "#3c6c90CC"},
    "L4 blue":      {"fill": "#5888a8",   "stroke": "#3c6c90"},
    "L4 green":     {"fill": "#58a888",   "stroke": "#3c906c"},
    "L4 orange":    {"fill": "#c49858",   "stroke": "#a87c3c"},
    "L4 purple":    {"fill": "#8a78a8",   "stroke": "#6e5c90"},
    "L4 red":       {"fill": "#b07070",   "stroke": "#944c4c"},
}

print("FILL COLORS — effective appearance after alpha compositing")
print()
print(f"{' ':<15} {'Raw Fill':<12} {'On Light':<12} {'CR':>6}   {'On Dark':<12} {'CR':>6}")
print("-" * 72)

for name, colors in hierarchy.items():
    fg = hex_to_rgba(colors["fill"])
    eff_light = composite(fg, LIGHT_BG)
    eff_dark = composite(fg, DARK_BG)
    cr_light = contrast_ratio(eff_light, LIGHT_BG)
    cr_dark = contrast_ratio(eff_dark, DARK_BG)
    print(f"{name:<15} {colors['fill']:<12} {rgb_to_hex(eff_light):<12} {cr_light:>5.2f}x  "
          f"{rgb_to_hex(eff_dark):<12} {cr_dark:>5.2f}x")

print()
print("TEXT READABILITY — black/white text contrast against effective fills")
print()
print(f"{' ':<15} {'Light fill':<12} {'Black':>6} {'White':>6}   "
      f"{'Dark fill':<12} {'Black':>6} {'White':>6}")
print("-" * 72)

for name, colors in hierarchy.items():
    fg = hex_to_rgba(colors["fill"])
    eff_light = composite(fg, LIGHT_BG)
    eff_dark = composite(fg, DARK_BG)
    bl = contrast_ratio(eff_light, (0, 0, 0))
    wl = contrast_ratio(eff_light, (255, 255, 255))
    bd = contrast_ratio(eff_dark, (0, 0, 0))
    wd = contrast_ratio(eff_dark, (255, 255, 255))
    print(f"{name:<15} {rgb_to_hex(eff_light):<12} {bl:>5.1f}x {wl:>5.1f}x  "
          f"{rgb_to_hex(eff_dark):<12} {bd:>5.1f}x {wd:>5.1f}x")

print()
print("HIERARCHY DIRECTION TEST")
print()
for mode, bg in [("Light", LIGHT_BG), ("Dark", DARK_BG)]:
    fills = []
    for name in ["L1 container", "L2 container", "L3 container", "L4 blue"]:
        fg = hex_to_rgba(hierarchy[name]["fill"])
        eff = composite(fg, bg)
        lum = relative_luminance(eff)
        fills.append((name, eff, lum))
    print(f"  {mode} mode (bg={'#ffffff' if mode == 'Light' else '#0d1117'}):")
    for name, eff, lum in fills:
        bar = '#' * int(lum * 40)
        print(f"    {name:<15} {rgb_to_hex(eff)}  luminance={lum:.3f}  {bar}")
    l1_lum = fills[0][2]
    l4_lum = fills[3][2]
    direction = "darker inward" if l4_lum < l1_lum else "lighter inward"
    print(f"    → {direction} ✓")
    print()
```

## Edge Style Legend

| Edge | Style | Meaning |
|------|-------|---------|
| Solid blue | `stroke:#4a90d9` | Standard data flow |
| Solid purple | `stroke:#8a78a8` | Auth / security flow |
| Solid orange | `stroke:#c49858` | Async / job flow |
| Dashed gray | `stroke:#8a8a8a, dasharray` | Asset / static delivery |
| Dashed red | `stroke:#d06050, dasharray` | Fallback / error path |

---

## Flat Peer Subgraphs — Color-Coordinated Groups

This pattern is for diagrams where **multiple peer-level subgraphs** each represent a distinct
semantic domain (not nested hierarchy). Each group gets its own color family: the subgraph
container uses the base color at **40% alpha** (`66` suffix), and child nodes use the same base
color at **100% opacity**.

### Color-Coordinated Group Palette

| Group | Container Fill | Container Stroke | Node Fill | Node Stroke |
|-------|---------------|-----------------|-----------|-------------|
| Green | `#34a87066` | `#1e88508C` | `#34a870` | `#1e8850` |
| Blue | `#4a90d966` | `#2c6cb08C` | `#4a90d9` | `#2c6cb0` |
| Orange | `#e8a83866` | `#c088288C` | `#e8a838` | `#c08828` |
| Purple | `#8e6aad66` | `#6e4a8d8C` | `#8e6aad` | `#6e4a8d` |
| Blue-gray | `#5a7a9066` | `#3e5e748C` | `#5a7a90` | `#3e5e74` |
| Red | `#d0605066` | `#a848388C` | `#d06050` | `#a84838` |

### Common Mistakes

> **`classDef`/`class` does NOT style subgraphs.** Subgraphs MUST use `style` directives.
> If you only define `classDef` and `class`, nodes will be colored but subgraph containers
> will render with the default transparent background — invisible against the document.

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily': 'Arial, sans-serif', 'fontSize': '13px', 'fontWeight': 'normal'}}}%%
flowchart TD
    subgraph TRUST["Consensus Layer"]
        T1["Block Validation"]
        T2["Notarization"]
        T3["Proof of Power"]
    end

    subgraph IDENTITY["Identity Layer"]
        I1["Self-Sovereign ID"]
        I2["KYC Badges"]
    end

    subgraph VOTE["Voting Layer"]
        V1["ZK Ballot"]
        V2["Schulze Tally"]
        V3["Result Archive"]
    end

    subgraph DATA["Data Layer"]
        D1["Chain-Backed DB"]
        D2["WORM Storage"]
    end

    subgraph APP["Application Layer"]
        A1["Deliberation UX"]
        A2["Delegation Viz"]
    end

    TRUST -->|"secures"| IDENTITY
    TRUST -->|"anchors"| DATA
    IDENTITY -->|"authorizes"| VOTE
    VOTE -->|"results to"| DATA
    APP -->|"reads/writes"| DATA
    APP -->|"submits ballots"| VOTE

    style TRUST fill:#34a87066,stroke:#1e88508C,stroke-width:2px
    style IDENTITY fill:#4a90d966,stroke:#2c6cb08C,stroke-width:2px
    style VOTE fill:#8e6aad66,stroke:#6e4a8d8C,stroke-width:2px
    style DATA fill:#e8a83866,stroke:#c088288C,stroke-width:2px
    style APP fill:#5a7a9066,stroke:#3e5e748C,stroke-width:2px

    classDef trust fill:#34a870,stroke:#1e8850,stroke-width:2px
    classDef identity fill:#4a90d9,stroke:#2c6cb0,stroke-width:2px
    classDef vote fill:#8e6aad,stroke:#6e4a8d,stroke-width:2px
    classDef data fill:#e8a838,stroke:#c08828,stroke-width:2px
    classDef app fill:#5a7a90,stroke:#3e5e74,stroke-width:2px

    class T1,T2,T3 trust
    class I1,I2 identity
    class V1,V2,V3 vote
    class D1,D2 data
    class A1,A2 app

    linkStyle 0 stroke:#34a870,stroke-width:2px
    linkStyle 1 stroke:#34a870,stroke-width:2px
    linkStyle 2 stroke:#4a90d9,stroke-width:2px
    linkStyle 3 stroke:#8e6aad,stroke-width:2px
    linkStyle 4 stroke:#5a7a90,stroke-width:2px
    linkStyle 5 stroke:#5a7a90,stroke-width:2px,stroke-dasharray:5 5
```

### Flat Peer Verification Checklist

- [ ] Each subgraph container is visually distinct from the document background
- [ ] Each group's container and nodes share the same color family
- [ ] Containers are lighter/subtler than their child nodes
- [ ] Five color groups are distinguishable from each other
- [ ] Edge colors match their source subgraph's color family
- [ ] All of the above hold in both light and dark mode
