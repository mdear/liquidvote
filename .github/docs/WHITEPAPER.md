<style>
/* Prince PDF typesetting — Markdown Preview Enhanced */
/* See PRINCE_FORMATTING_RULES.md for the full specification. */
@page {
  size: letter;
  margin: 2.5cm 2cm 2.5cm 2cm;
  orphans: 4;
  widows: 4;
}
p {
  orphans: 4;
  widows: 4;
}
/* Title page: generous top margin, no header/footer */
@page:first {
  margin-top: 8cm;
}
/*
 * HEADINGS — no automatic page breaks anywhere.
 * All page breaks are controlled by explicit <div style="break-before: page;">
 * wrappers in the document body. This prevents Prince from stranding
 * Part headings, section headings, or the TOC title on their own pages.
 */
h1, h2 {
  break-before: auto;
  break-after: avoid;   /* keep heading attached to following content */
}
h3, h4 {
  break-after: avoid;
}
/* Never split tables, blockquotes, code blocks, or figures across pages */
table, blockquote, pre, figure {
  break-inside: avoid;
}
/* Keep short lists together */
ul, ol {
  break-inside: avoid;
}
/* Allow TOC list to span pages */
.toc-wrapper ul {
  break-inside: auto;
}
/* Allow long lists to break across pages when wrapped */
.allow-list-break ol {
  break-inside: auto;
}
/* Appendix C — compact to fit on a single page */
.appendix-compact {
  font-size: 0.8em;
}
/* Keep-together utility: wrap any block to prevent Prince splitting it */
.keep-together {
  break-inside: avoid;
}
/* Explicit page-break utility */
.page-break {
  break-before: page;
}
/* Appendix tables — allow page breaks since these are large multi-page tables */
.appendix-table table {
  break-inside: auto;
}
/* Design principles table — compact to fit on one page with heading */
.compact-table, .compact-table td, .compact-table th {
  font-size: 0.9em;
  padding: 2px 6px;
}
/* Security table — compact to fit heading + table on one page */
.security-table, .security-table td, .security-table th {
  font-size: 0.85em;
  padding: 2px 5px;
}
/* Appendix tables — slightly compact to reduce orphaned overflow */
.appendix-table, .appendix-table td, .appendix-table th {
  font-size: 0.9em;
}
/* Version history table */
.version-table, .version-table td, .version-table th {
  font-size: 0.82em;
  padding: 2px 5px;
}
</style>

<!-- Title page — everything on one page, no page break before the h1 -->

<h1 align="center" style="break-before: auto; margin-top: 0;">LiquidVote</h1>

<h3 align="center"><em>A Decentralized Democratic Operating System<br/>for Canada — and the World</em></h3>

<p align="center">
  <strong>White Paper · v1.7 · March 2026</strong><br/>
  <a href="https://liquidvote.ca">liquidvote.ca</a>
</p>

<p align="center">
  <em>"You never change things by fighting the existing reality.<br/>
  To change something, build a new model that makes the existing model obsolete."</em><br/>
  — Buckminster Fuller
</p>

---

<p align="center">
<strong>Authors</strong><br/>
Myles Dear · Kyle Kemper<br/>
and the LiquidVote community
</p>

<div class="toc-wrapper" style="break-before: page;">

## Table of Contents

- [Executive Summary](#executive-summary)
- [Part I — The Case for Change](#part-i--the-case-for-change)
  - [1. The Stage Is Set](#1-the-stage-is-set)
  - [2. Why the Current System Fails](#2-why-the-current-system-fails)
  - [3. The Convergence Moment](#3-the-convergence-moment)
- [Part II — The Vision](#part-ii--the-vision)
  - [4. Liquid Democracy Explained](#4-liquid-democracy-explained)
  - [5. LiquidVote: The Platform](#5-liquidvote-the-platform)
  - [6. Design Principles](#6-design-principles)
- [Part III — How It Works](#part-iii--how-it-works)
  - [7. Self-Sovereign Identity](#7-self-sovereign-identity)
    - [Acquiring a LiquidVote Identity](#acquiring-a-liquidvote-identity)
    - [The Three Authorities — How VerusID Protects Every Citizen](#the-three-authorities--how-verusid-protects-every-citizen)
    - [Key Recovery — When Keys Are Lost](#key-recovery--when-keys-are-lost)
  - [8. Deliberation — Where Ideas Grow](#8-deliberation--where-ideas-grow)
  - [9. Delegation — Liquid Representation](#9-delegation--liquid-representation)
  - [10. Voting — Private, Provable, Permanent](#10-voting--private-provable-permanent)
  - [11. The Shadow Parliament](#11-the-shadow-parliament)
  - [12. Civic Education — Learn to Govern](#12-civic-education--learn-to-govern)
  - [12a. Last-Mile Inclusion — No Canadian Left Behind](#12a-last-mile-inclusion--no-canadian-left-behind)
    - [Identity Acquisition for Low-Tech Citizens](#identity-acquisition-for-low-tech-citizens)
    - [Key Recovery for Low-Tech Citizens](#key-recovery-for-low-tech-citizens)
- [Part IV — The Architecture](#part-iv--the-architecture)
  - [13. Technology Stack](#13-technology-stack)
  - [14. The Five Layers](#14-the-five-layers)
    - [The Case for Verus](#the-case-for-verus)
    - [Fractal Blockchains — How LiquidVote Scales to a Nation](#fractal-blockchains--how-liquidvote-scales-to-a-nation)
  - [15. Security & Resilience](#15-security--resilience)
- [Part V — The Road Ahead](#part-v--the-road-ahead)
  - [16. Phased Delivery](#16-phased-delivery)
  - [17. Funding & Sustainability](#17-funding--sustainability)
  - [18. Legal Framework & Privacy](#18-legal-framework--privacy)
  - [19. Governance of the Platform Itself](#19-governance-of-the-platform-itself)
  - [20. Known Weaknesses & Open Gaps — An Honest Assessment](#20-known-weaknesses--open-gaps--an-honest-assessment)
  - [21. Call to Action](#21-call-to-action)
- [Appendix A — Glossary](#appendix-a--glossary)
- [Appendix B — Architectures Evaluated & Discarded](#appendix-b--architectures-evaluated--discarded)
- [Appendix C — Academic References](#appendix-c--academic-references)
- [Appendix D — About the Team](#appendix-d--about-the-team)

</div>

## Table of Figures

| Figure | Title | Section |
|--------|-------|---------|
| 1 | Deliberation Four Phases | [§8 Deliberation](#8-deliberation--where-ideas-grow) |
| 2 | Topic-Based Delegation | [§9 Delegation](#9-delegation--liquid-representation) |
| 3 | Delegation Reward Decay | [§9 Delegation](#9-delegation--liquid-representation) |
| 4 | Shadow Parliament Flow | [§11 Shadow Parliament](#11-the-shadow-parliament) |
| 5 | Civic Education Learning Tree | [§12 Civic Education](#12-civic-education--learn-to-govern) |
| 6 | Five-Layer Architecture Stack | [§14 The Five Layers](#14-the-five-layers) |
| 7 | Fractal Blockchain Hierarchy | [§14 Fractal Blockchains](#fractal-blockchains--how-liquidvote-scales-to-a-nation) |

<div style="break-before: page;"></div>

## Executive Summary

Canada's democratic infrastructure was designed before electricity. In a world of real-time global communication, blockchain, and artificial intelligence, citizens still exercise their democratic voice once every four years by marking an X on a slip of paper — then wait silently while representatives vote according to party whips rather than constituent conscience.

**LiquidVote changes this.**

LiquidVote is a free, open-source, decentralized platform that gives every Canadian a continuous voice in governance — not through revolution, but through *construction*. Built on the proven [LiquidFeedback](https://liquidfeedback.org) deliberation engine and the [Verus](https://verus.io) blockchain, LiquidVote enables citizens to:

- **Deliberate** on issues in structured, phased discussions that protect minority voices
- **Delegate** their vote on any topic to someone they trust — and reclaim it at any moment
- **Vote** using secret ballots backed by zero-knowledge cryptographic proofs
- **Learn** through gamified civic education that qualifies them for progressively complex issues
- **Watch** actual government legislation debated in a citizen-run "shadow parliament"

The platform is designed with a 100-year horizon. It is politically neutral, nationally deployable, and internationally replicable. Canada is the first plugin; the architecture is for the world.

This white paper lays out the problem, the vision, and the technical blueprint for building LiquidVote — so that together, we can build a new model that makes the existing one obsolete.

<div style="break-before: page;"></div>

# Part I — The Case for Change

## 1. The Stage Is Set

> *"I don't have the complete prescription for how this system is to be built, but I do believe in the power of the people, along with radical collaboration to build these new systems that are needed."*
> — Kyle Kemper, *CanaDAO: How We Return Power to The People*, Booklet #1

In 2022, Kyle Kemper published the founding manifesto of what would become LiquidVote. He described a Canada in which *"most people don't really have a voice in their own democracy"* — a system *"not designed to accomplish its stated purpose"* but rather to *"maintain the status quo of hierarchical power, starting with the ruling-elite class and trickling down to the people."*

Kemper's booklet posed a simple question that became the seed of this project:

> *"What becomes possible when Canadians have a real voice in our governance model?"*

The answer, this white paper argues, is LiquidVote.

<div style="break-before: page;"></div>

## 2. Why the Current System Fails

The founding booklet identified five structural failures in Canadian democracy. Four years of research by the LiquidVote community have deepened and substantiated each one:

### 2.1 Tyranny of the Majority

Canada's first-past-the-post system manufactures false majorities. In the 2021 federal election, the Liberal Party received 33.7% of the popular vote — less than the Conservatives — yet won governing-party status. The People's Party of Canada received 5% of the national popular vote and won zero seats. The system is, as Kemper writes, *"by design a very unfair system."*

The electoral reform movement has been fighting this problem for decades. Fair Vote Canada has championed proportional representation, and a **Charter Challenge** (charterchallenge.ca) arguing that FPTP violates Canadians' democratic rights reached a court date in September 2023. London, Ontario adopted ranked-choice voting in 2018 — only to have it **removed by the Ford government** in 2020. Alaska's ranked-choice voting has faced similar rollback efforts. Even the Ontario Citizens' Assembly on Electoral Reform, a formal government body, could not force change.

But as community member Blain Cellars articulated, replacing FPTP with proportional representation is *"at best, like going from horse and buggy to a Model-T."* The Fair Vote community, while *"amazingly active,"* remains *"completely uninterested in liquid democracy"* as the generational leap beyond static electoral systems. LiquidVote does not merely change how votes are counted — it changes **when**, **how often**, and **by whom** votes are cast.

### 2.2 Accountability on Geological Timescales

> *"One problem: representatives' accountability is modeled on multi-year timescales, when technology exists to do delegation on the order of days and hours."*
> — RyanCoordinator, CanaDAO Discord, June 2022

Between elections, citizens have no meaningful mechanism to influence their representatives. The "email your MP" model is, as early community member Cdogg put it, *"a highly ineffective mechanism for holding leaders accountable."*

### 2.3 Party Whipping

Elected members are routinely *"whipped"* into voting along party lines instead of by their own conscience. The representative's personal judgment — the very thing constituents elected — is overridden by centralized party leadership.

### 2.4 Media Capture

The founding booklet notes that as of 2019, 25% of Canadian journalist salaries were subsidized by the federal government through a tax credit. This structural dependency compromises the independence of the very institution meant to hold power accountable.

### 2.5 The Voter Paradox

The current system asks citizens to make a single, high-stakes decision (which party/candidate) once every four years, based on campaign platitudes, rather than engaging them in the ongoing, nuanced business of governance. Voters *"might not actually be aware of what they're voting for,"* as Kemper puts it — not out of apathy, but because the system was never designed to inform or include them.

<div style="break-before: page;"></div>

## 3. The Convergence Moment

Three converging forces make this the moment to build:

**Technology maturity.** The blockchain and zero-knowledge proof infrastructure required for provably fair, anonymous, censorship-resistant voting finally exists at production quality. The Verus blockchain — with L1 identity at consensus level, native ZK-SNARKs, and quantum-resistant cryptography — did not exist when electronic voting was first debated. It does now.

**Democratic erosion.** Citizens across the political spectrum — from Freedom Convoy participants to climate activists — share a common frustration: the system does not hear them. Trust in institutions is at historic lows. As Kemper observed: *"Faith in government is at an all-time low, while faith in the people is at an all-time high."*

**Proven prior art.** LiquidFeedback, the open-source liquid democracy engine from Germany, has been refined for over a decade. Its Schulze ranked-choice algorithm, phased deliberation model, and minority voice protection are battle-tested. What it lacked — secret ballots, decentralized identity, and blockchain integrity — are exactly the components LiquidVote adds.

<div style="break-before: page;"></div>

# Part II — The Vision

## 4. Liquid Democracy Explained

Liquid democracy occupies the sweet spot between direct democracy (everyone votes on everything — impractical) and representative democracy (you vote for someone who votes on everything — unaccountable).

In a liquid democracy, every citizen **always** has the right to vote directly on any issue. But for topics where they lack time or expertise, they can **delegate** their vote to someone they trust — a neighbor, an expert, an activist, a family member. That delegation is:

- **Topic-specific** — delegate your environmental vote to a climate scientist, your tax vote to an accountant
- **Transitive** — your delegate can re-delegate to a more specialized expert
- **Instantly revocable** — change your mind at any time, on any issue
- **Overridable** — cast a direct vote on any issue and your delegation is automatically reclaimed

The result is a system that is as participatory as you want it to be — and no less representative than what we have today. As Kemper wrote:

> *"This system works so well because it is fluid and liquid, and it can adapt to meet the needs and desires of Canadians."*

<div style="break-before: page;"></div>

## 5. LiquidVote: The Platform

LiquidVote is the concrete implementation of this vision. It is:

| What it is | What it is not |
|---|---|
| A civic engagement platform | A replacement for government |
| A tool for deliberation, delegation, and voting | A social media network |
| Politically neutral infrastructure | Affiliated with any party or ideology |
| Free, open-source, and auditable | Proprietary or controlled by any company |
| Designed for all Canadians | Designed only for the technically literate |
| A 100-year project | A quick fix |

LiquidVote operates as a **dual-power structure** — running alongside existing government, not in opposition to it. It creates a parallel space where citizens deliberate on real issues, build consensus, and surface the will of the people in a way that elected representatives can choose to consult, adopt, or ignore at their discretion.

Over time, as the legitimacy and reach of citizen decisions grow, the pressure to listen becomes irresistible. Not through confrontation — but through construction.

## 6. Design Principles

These principles have been refined across four years of community deliberation, 42+ working sessions, and the study of dozens of academic papers:

| # | Principle | In Practice |
|---|---|---|
| 1 | **Decentralized-first** | No single server, company, or government can shut the platform down |
| 2 | **Privacy by default** | Your vote is secret unless you choose otherwise; your identity reveals only what you prove via zero-knowledge proofs |
| 3 | **No back doors** | No master keys, no skeleton keys, no administrator overrides — period |
| 4 | **Censorship resistant** | Nodes run in private homes, not data centers a government can subpoena |
| 5 | **Nation-agnostic core** | Canada is the first "plugin" — the architecture serves any democracy |
| 6 | **Free and open source** | Every citizen can inspect how their vote is counted |
| 7 | **Politically neutral** | The infrastructure is morally agnostic; it serves all voices equally |
| 8 | **Build on proven foundations** | We extend LiquidFeedback and Verus rather than reinventing wheels |
| 9 | **Accessible to all** | From smartphone users to housebound elders without internet — tangible credentials, mobile election officers, multi-channel verification, WCAG 2.1/AODA compliance |
| 10 | **100-year horizon** | Decisions favor durability over convenience |

<div style="break-before: page;"></div>

# Part III — How It Works

## 7. Self-Sovereign Identity

Every LiquidVote participant owns a **VerusID** — a self-sovereign digital identity stored on the Verus blockchain at L1 consensus level. Unlike a username in a database, a VerusID:

- Cannot be revoked by any central authority
- Is quantum-resistant (Falcon-512 cryptography)
- Supports hierarchical namespacing: `voter.LiquidVote.Ontario.Ottawa@`
- Carries badges and credentials that the user controls

### Acquiring a LiquidVote Identity

A prospective delegator, deliberator, or voter acquires their VerusID through a graduated process that matches the progressive trust tiers described above:

**Level 0 — Observer (email only).** The citizen downloads the LiquidVote app (or visits a community kiosk). They provide an email address. The app creates a VerusID under the LiquidVote namespace (e.g., `citizen42.LiquidVote@`) and generates cryptographic keys on the citizen's device. The citizen provides **no** government documentation, name, or personal information at this tier. They can browse issues and participate in open polls immediately.

**Level 1 — Community (peer-vouched).** To deliberate and delegate, the citizen needs at least one existing Level 1+ member to vouch for them — attesting via their own VerusID that the applicant is a real person. This peer-vouching produces a cryptographic badge on the applicant's VerusID. No government documents are required. The citizen provides **only** whatever they choose to share with their voucher — the system records only the attestation, not the conversation.

<div style="break-before: page;"></div>

**Level 2 — Verified (government ID).** To cast binding votes, the citizen completes identity verification through a trusted partner (e.g., valu.earth). The citizen presents a government-issued photo ID (passport, driver's licence, provincial health card) to the verification partner — **not** to LiquidVote. The partner confirms the citizen is a Canadian citizen of voting age and issues a cryptographic attestation to the citizen's VerusID. The attestation proves eligibility; the underlying document (name, photo, ID number) is **never recorded on-chain** and is never visible to LiquidVote, other voters, or chain validators. Every eligibility check passes through a zero-knowledge proof barrier: the system confirms *that* the citizen qualifies without learning *who* they are.

**Level 3 — Authority (in-person).** Citizens who wish to serve as credential issuers or election officials undergo face-to-face verification by existing Level 3 authorities, following the same chain-of-trust model used in traditional elections.

At every level, the citizen controls what is stored. The VerusID itself — the human-readable name, the identity address, and any attached badges — lives on-chain. Private data never does.

<div style="break-before: page;"></div>

### The Three Authorities — How VerusID Protects Every Citizen

Every VerusID is created with three separate authorities, each a distinct bundle of powers. This is not a LiquidVote design — it is a **Verus protocol feature at L1 consensus level**, verified in Verus's official documentation and the published article *"How Verus Tames the Wild Private Key"* (Crypto Letters, Medium, September 2020):

1. **Primary authority** — the citizen's day-to-day keys. Can receive deposits, spend, sign, stake, modify ID information, lock, and unlock the identity.
2. **Revocation authority** — assigned to a separate VerusID. Can revoke (disable) the primary authority, preventing the identity from spending or signing. Only the revocation authority can change itself — the citizen's primary keys cannot alter this assignment.
3. **Recovery authority** — assigned to a separate VerusID. After a revocation, the recovery authority can reassign primary authority to a **new** set of keys, restoring full functionality to the identity. All assets, badges, delegations, and history remain bound to the VerusID — only the controlling keys change.

<div style="break-before: page;"></div>

During LiquidVote registration, the app guides the citizen through assigning their revocation and recovery authorities. The recommended configurations:

<div class="keep-together">

| Citizen profile | Revocation authority | Recovery authority |
|---|---|---|
| **Tech-comfortable** | A trusted family member or friend's VerusID | A different trusted contact's VerusID, or a municipal credential office VerusID |
| **Non-technical** | A trusted family member or friend's VerusID | A municipal credential office VerusID (multisig) |
| **Institutional care** | The care facility's VerusID (with citizen's family member co-signing via multisig) | A municipal credential office VerusID |

In every case, the revocation and recovery authorities are **other people or institutions** — never the citizen's own primary identity. This separation is the core of the security model: a thief who steals your keys cannot also revoke or recover your identity.

Because these authorities are themselves VerusIDs, **multisig** configurations are possible — requiring, for example, 2-of-3 family members to agree before recovery proceeds. This prevents any single person from unilaterally seizing the citizen's identity.

</div>

<div style="break-before: page;"></div>

### Key Recovery — When Keys Are Lost

**If a citizen loses their primary keys** — a forgotten PIN, a damaged steel plate, a stolen phone — the VerusID protocol's recovery mechanism works as follows:

1. **Revoke.** The revocation authority disables the compromised identity. The identity can no longer spend, sign, or vote — but it continues to hold all assets, badges, and delegations.
2. **Generate new keys.** A new cryptographic key pair is generated on a secure device.
3. **Recover.** The recovery authority reassigns primary authority to the new keys. The VerusID is restored to full functionality with new, secret keys. The old keys become useless — they control nothing.

All delegations, badges, course completions, voting history, and credentials remain intact because they are bound to the **VerusID identity address**, not to any particular set of keys. The citizen's democratic record survives any key loss.

<div class="keep-together">

**Verus Vault adds a time-lock safety net.** If an identity is locked with a time delay (e.g., 10,080 blocks ≈ 1 week), an attacker who steals the primary keys must first request an unlock and then wait for the delay to expire. This unlock request is **public on the blockchain** — the citizen (or their recovery authority) receives an alert and has the full delay period to revoke and recover before any damage occurs.

This is fundamentally different from cryptocurrency wallets where a lost seed phrase means permanent, irrecoverable loss. VerusID's L1 recovery mechanism means that **no citizen is ever permanently locked out of their democratic participation.**

</div>

<div class="keep-together">

### Liveness

The system includes a **liveness bit** — a periodic attestation that the identity holder is alive. Only a recognized authority (such as a provincial coroner's office, via cryptographic multisig) can mark an identity as deceased, preventing dead-person voting and ensuring that delegated power doesn't accumulate to inactive accounts.

</div>

<div style="break-before: page;"></div>

## 8. Deliberation — Where Ideas Grow

Voting without deliberation is just opinion polling. LiquidVote's deliberation engine, inherited from LiquidFeedback, ensures that before any vote is cast, ideas are tested, refined, and challenged:

### The Four Phases

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily': 'Arial, sans-serif', 'fontSize': '13px', 'fontWeight': 'normal'}}}%%
graph LR
    D["**Discussion**<br/>Propose ideas<br/>Add competing initiatives<br/>Suggest improvements"]
    V["**Verification**<br/>Freeze ideas<br/>Verify supporters<br/>Administer prerequisites"]
    Vo["**Voting**<br/>Ranked secret<br/>or open ballot"]
    R["**Result**<br/>Schulze method<br/>winner"]

    D --> V --> Vo --> R

    classDef phase1 fill:#4a90d9,stroke:#2c6cb0,stroke-width:2px
    classDef phase2 fill:#8a78a8,stroke:#6e5c90,stroke-width:2px
    classDef phase3 fill:#34a870,stroke:#1e8850,stroke-width:2px
    classDef phase4 fill:#c49858,stroke:#a87c3c,stroke-width:2px

    class D phase1
    class V phase2
    class Vo phase3
    class R phase4

    linkStyle 0,1,2 stroke:#4a90d9,stroke-width:2px
```

**What makes this different from a poll:**

- **Competing initiatives** — anyone can propose a better-worded alternative to a badly-framed question. You never face a forced binary choice.
- **Minority voice protection** — algorithms ensure that smaller perspectives get a fair hearing, while preventing noisy minorities from dominating.
- **Democratic revision control** — initiative text can be collaboratively edited, GitHub-style, with full version history and community approval of changes.
- **Qualification prerequisites** — initiative creators can require that voters demonstrate understanding of the topic through course completion before casting a ballot (see [§12 Civic Education](#12-civic-education--learn-to-govern)).

<div style="break-before: page;"></div>

## 9. Delegation — Liquid Representation

Delegation is the beating heart of liquid democracy. In LiquidVote, you can assign your vote on any topic to a delegate you trust:

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily': 'Arial, sans-serif', 'fontSize': '13px', 'fontWeight': 'normal'}}}%%
graph LR
    You["**You**"]
    SC["Dr. Sarah Chen<br/>_climate scientist_"]
    MW["Marcus Williams<br/>_teacher_"]
    HC["**Vote directly**"]
    AJ["Aunt Jean<br/>_general trust_"]

    You -->|Environment| SC
    You -->|Education| MW
    You -->|Healthcare| HC
    You -->|Everything else| AJ

    classDef voter fill:#4a90d9,stroke:#2c6cb0,stroke-width:2px
    classDef delegate fill:#34a870,stroke:#1e8850,stroke-width:2px
    classDef direct fill:#c49858,stroke:#a87c3c,stroke-width:2px

    class You voter
    class SC,MW,AJ delegate
    class HC direct

    linkStyle 0,1,3 stroke:#34a870,stroke-width:2px
    linkStyle 2 stroke:#c49858,stroke-width:2px
```

Your delegates can re-delegate to further experts (transitive delegation), creating chains of trust. At every point in the chain:

- You can **see** how your delegate voted
- You can **reclaim** your vote instantly
- You can **override** any delegation by casting a direct vote
- Your delegate's **accountability** is transparent and public

**Safeguards against power concentration:**

| Mechanism | Purpose |
|---|---|
| Configurable depth limit (default: 10 hops) | Prevents infinite delegation chains |
| Quarterly mandatory personal vote | Prevents total delegation apathy |
| Radioactive decay | Inactive delegates gradually lose delegated power |
| Concentration dashboard | Publicly visible metrics on who holds how much delegated weight |

### Delegation Rewards: A "Lightweight Version of Running for Office"

Why would anyone accept the responsibility of being a delegate? In LiquidVote, delegates who accumulate delegations earn a share of their delegators' staking-pool rewards — creating a financial incentive roughly proportional to civic influence.

**How it works:** When a voter delegates, 25% of their staking-pool reward flows up the delegation chain with **geometric decay** — each hop halves the amount. The voter keeps the other 75%. Voters who vote directly keep 100%.

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily': 'Arial, sans-serif', 'fontSize': '13px', 'fontWeight': 'normal'}}}%%
graph TD
    R["**Staking reward: 32 units**"]
    VK["75% kept by voter<br/>24 units"]
    DP["25% delegation pool<br/>8 units"]
    D1["D1 direct delegate<br/>4 units — 50% of pool"]
    D2["D2 delegate's delegate<br/>2 units — 25%"]
    D3["D3: 1 unit — 12.5%"]
    DN["... halves at each hop"]

    R --> VK
    R --> DP
    DP --> D1
    DP --> D2
    DP --> D3
    DP --> DN

    classDef reward fill:#4a90d9,stroke:#2c6cb0,stroke-width:2px
    classDef voter fill:#34a870,stroke:#1e8850,stroke-width:2px
    classDef pool fill:#c49858,stroke:#a87c3c,stroke-width:2px
    classDef delegate fill:#8a78a8,stroke:#6e5c90,stroke-width:2px

    class R reward
    class VK voter
    class DP pool
    class D1,D2,D3,DN delegate

    linkStyle 0 stroke:#34a870,stroke-width:2px
    linkStyle 1 stroke:#c49858,stroke-width:2px
    linkStyle 2,3,4,5 stroke:#8a78a8,stroke-width:2px
```

**The "inverted pyramid":** Unlike traditional power structures where those at the top earn the most, LiquidVote's degradation function ensures that the **direct delegate** — the person closest to the voter — earns the largest share. Being a trusted, accessible community representative is more rewarding than being a distant power-broker.

<div style="break-before: page;"></div>

**What delegates earn in practice:**

| Delegations | Per-Referendum Income | Civic Equivalent |
|------------|----------------------|-----------------|
| 50 | ~200 native units (~7× a regular voter) | Neighbourhood organizer |
| 500 | ~2,000 units (~63×) | Community leader |
| 2,000 | ~8,000 units (~250×) | Riding-level figure |

Across multiple referendums per year, a respected community figure with a few hundred delegations can earn meaningful — but not corrupting — income. This is the delegation equivalent of "running for office": earn trust, accumulate delegations, receive proportional rewards. No campaign donations, no fundraising dinners — just demonstrated civic competence.

<div style="break-before: page;"></div>

## 10. Voting — Private, Provable, Permanent

When it comes time to cast your ballot, LiquidVote offers what no other system has achieved: **a vote that is simultaneously secret, verifiable, and tamper-proof.**

### The Secret Ballot

LiquidFeedback — the world's most sophisticated open-source liquid democracy engine — has one critical limitation: it only supports **open ballots**, where everyone can see how you voted. This was acknowledged by its creators as the reason it could never scale to national use, where secret ballots are essential to prevent coercion.

LiquidVote solves this with **zero-knowledge proofs.** When you vote:

1. You construct a cryptographic proof that demonstrates:
   - [x] You hold a valid, live identity
   - [x] You are in the correct jurisdiction for this issue
   - [x] You have met the qualification prerequisites
   - [!] You do NOT reveal who you are

2. Your encrypted ballot is recorded on an ephemeral Verus sub-chain dedicated to this vote

3. After the voting period ends, threshold decryption reveals the ballots without linking them to identities, and the **Schulze beatpath ranked-choice method** determines the winner

4. A 32-byte cryptographic proof is permanently anchored to the main Verus chain; the sub-chain data is archived and the chain abandoned

**The result:** Every citizen can verify that their vote was counted. No one — not the government, not the platform operators, not even the voter themselves under duress — can prove how any individual voted.

<div style="break-before: page;"></div>

## 11. The Shadow Parliament

One of LiquidVote's most powerful features is the **Shadow Parliament**: a live mirror of actual government legislation where citizens deliberate and vote on the same bills that Parliament is considering.

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily': 'Arial, sans-serif', 'fontSize': '13px', 'fontWeight': 'normal'}}}%%
graph TD
    A["Gov introduces Bill C-XXX"]
    B["LiquidVote federates<br/>the bill automatically"]
    C["Citizens deliberate via<br/>LiquidFeedback initiative model"]
    D["Citizens vote using<br/>Schulze ranked-choice"]
    E["Citizen signal published<br/>& shared with officials"]

    A --> B --> C --> D --> E

    classDef gov fill:#5a7a90,stroke:#3e5e74,stroke-width:2px
    classDef platform fill:#4a90d9,stroke:#2c6cb0,stroke-width:2px
    classDef citizen fill:#34a870,stroke:#1e8850,stroke-width:2px
    classDef result fill:#c49858,stroke:#a87c3c,stroke-width:2px

    class A gov
    class B platform
    class C,D citizen
    class E result

    linkStyle 0,1,2,3 stroke:#4a90d9,stroke-width:2px
```

The Shadow Parliament covers **all three levels of government** — federal, provincial, and municipal. Bills are automatically presented to users based on their geographic jurisdiction. Over time, this creates an unprecedented, continuous, granular record of what Canadians actually want — not what pollsters infer from a sample of 1,000 phone calls.

<div style="break-before: page;"></div>

## 12. Civic Education — Learn to Govern

> *"Delegation requires no qualifications, but voting on complex issues in national governance requires prerequisites to be met."*
> — LukaBloomRox, Working Session Notes, June 2023

LiquidVote does not assume that every citizen is prepared to vote on every issue. Instead, it builds **civic education directly into the platform** through a gamified learning system that qualifies citizens for progressively complex topics.

### The Learning Tree

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily': 'Arial, sans-serif', 'fontSize': '13px', 'fontWeight': 'normal'}}}%%
graph TD
    L0["**Level 0: Observer**<br/>Create account, verify email<br/>_View issues, join open polls_"]
    L1["**Level 1: Citizen**<br/>Complete 'How Democracy Works'<br/>_Deliberate, delegate, join all polls_"]
    L2["**Level 2: Topic Learner**<br/>Complete a topic course<br/>_Qualify as delegate in that topic_"]
    L3["**Level 3: Topic Expert**<br/>Advanced course + endorsement<br/>_Author courses, issue credentials_"]
    L4["**Level 4: Governance Contributor**<br/>Platform governance course<br/>_Propose changes to LiquidVote_"]

    L0 --> L1 --> L2 --> L3 --> L4

    classDef level0 fill:#5a7a90,stroke:#3e5e74,stroke-width:2px
    classDef level1 fill:#4a90d9,stroke:#2c6cb0,stroke-width:2px
    classDef level2 fill:#34a870,stroke:#1e8850,stroke-width:2px
    classDef level3 fill:#8a78a8,stroke:#6e5c90,stroke-width:2px
    classDef level4 fill:#c49858,stroke:#a87c3c,stroke-width:2px

    class L0 level0
    class L1 level1
    class L2 level2
    class L3 level3
    class L4 level4

    linkStyle 0,1,2,3 stroke:#4a90d9,stroke-width:2px
```

Each course completion is written as a **badge on your VerusID** — a W3C Verifiable Credential that is cryptographically provable and optionally time-limited (requiring periodic refresher training).

Users see a personalized feed of issues. Those they're qualified for appear in full; those one level away appear **greyed out** — a gentle nudge that says *"you're almost there."*

### How Courses Are Built

The courseware pipeline is unlike anything in civic technology:

**1. Human-authored scripts.** Course content begins as text written in Markdown and Sphinx ReStructuredText — version-controlled in a Git repository like any software codebase.

**2. AI-generated video.** Those scripts are rendered into professional video by AI platforms (Synthesia, HeyGen), complete with configurable avatars, emotional expressions, and automatic closed-captioning. A CI/CD pipeline means that when a teacher pushes a script change to the repository, a new video is automatically rendered, previewed, and published.

**3. Crowd-sourced by educators.** The initial corpus of course content is envisaged as being **crowd-sourced from high school civics teachers** across Canada — professionals who have the pedagogical skill and subject-matter grounding to create accessible, politically balanced educational content.

**4. Governed by graduates.** Here is the critical governance innovation: **only citizens who have passed a course earn the right to deliberate and vote on changes to that course.** Updates follow the same LiquidFeedback initiative model used for legislation — proposals to modify content are submitted as suggestions (like GitHub issues) or full change proposals (like pull requests), and the community of course graduates votes. This means:

- No single author can maintain permanent editorial control
- All perspectives eventually gain a voice as more people from diverse backgrounds complete the course
- Content that is too biased can be challenged and corrected
- The system is **self-aligning** — it improves over time

As LukaBloomRox wrote: *"All echo chambers would have a chance to contribute to the course content (left, center, right, white, black, red, ...) and any course could be challenged as being too biased one way or another."*

**5. Accessible to all.** Videos include descriptive audio tracks, sign language avatars (via services like Signapse AI), and automatically simplified versions for citizens with cognitive disabilities.

<div style="break-before: page;"></div>

## 12a. Last-Mile Inclusion — No Canadian Left Behind

A platform that only serves the digitally connected is a platform that reinforces the very exclusion it claims to fight. LiquidVote's design addresses the hardest problem in democratic technology: **how do you include the grandmother in a nursing home, the veteran with no smartphone, the citizen with quadriplegia, the elder in a remote community with no internet?**

### The Principle

> *"If bitcoin addresses can be kept on chunks of metal then surely there must be a way to register a vote digitally and securely through low tech in the last mile."*
> — LukaBloomRox, February 2025

Mail-in ballots are **explicitly rejected** — the project cites LiquidFeedback's own research on how they can be gamed. Instead, LiquidVote designs for in-person or officer-assisted verification at every step.

<div class="keep-together">

### Tangible Credentials for Non-Tech Citizens

Not everyone has a smartphone. Verus Verifiable Digital Credentials can be encoded into **physical objects** that serve the same function:

- **Stainless steel plates** etched with QR codes — fireproof, waterproof, durable for decades
- **NFC tap-to-verify cards** — stored in RFID/Faraday pouches; a blind citizen scans their card and a voice assistant confirms their credential
- **Wearable smart bracelets or rings** — fingerprint or voice-activated authentication for citizens with quadriplegia, Parkinson's, or cognitive impairments
- **Printed QR codes** — low-cost paper credentials storable in a wallet or home safe

A doctor can write a **medical badge** onto a citizen's VerusID certifying a disability, and the system automatically adapts: simpler language, audio-first interfaces, larger text, or cognitively simplified course content.

</div>

<div style="break-before: page;"></div>

### Identity Acquisition for Low-Tech Citizens

A citizen who has never owned a smartphone — a grandmother in a nursing home, an elder in a remote community, a veteran with no interest in technology — can still acquire a LiquidVote identity through an entirely offline, in-person process:

1. **Visit a credential office or community event.** Municipal libraries, community centres, seniors' residences, and band council offices serve as registration points. During election periods, Mobile Credential Officers travel to nursing homes, reserves, and rural outposts.
2. **Bring what you have.** At Level 0, the citizen needs only a working email address (a family member's is acceptable — it is used only for account recovery notifications). At Level 2, they present a government-issued photo ID to the credential officer — the same ID they would show to vote in any federal or provincial election.
3. **The officer creates the VerusID.** Using a secure credential terminal, the officer creates a VerusID under the LiquidVote namespace, generates the cryptographic keys, and assigns the revocation and recovery authorities. The citizen **does not** need to understand cryptography. They make one decision: *"Who do you trust to help you get back in if you lose your card?"* — a family member, a friend, or the credential office itself. That trusted party becomes the recovery authority.
4. **The citizen leaves with a physical credential.** The keys are encoded onto a tangible token — an NFC tap card, a stainless steel plate etched with a QR code, or a printed QR card in a protective sleeve. The citizen also receives a plain-language instruction sheet explaining what the card does and who to call if it is lost.
<div class="keep-together">

5. **Nothing is memorised.** There is no seed phrase to write down, no PIN to remember (unless the citizen wants one as an extra layer), no app to install. The physical credential **is** the key.

The entire process takes under ten minutes and is no more complex than obtaining a library card.

</div>

<div style="break-before: page;"></div>

### Key Recovery for Low-Tech Citizens

When a non-technical citizen loses, damages, or has their credential stolen, the recovery process mirrors the simplicity of replacing a lost bank card — not the terror of losing a cryptocurrency seed phrase:

1. **Report the loss.** The citizen (or their family member) contacts the credential office by phone, in person, or through a Mobile Credential Officer visit. They say: *"I lost my card."*
2. **Revoke the old keys.** The **revocation authority** — either the credential office or the citizen's designated trusted contact — revokes the compromised identity. From this moment, the old card is useless. It cannot vote, sign, delegate, or spend. All assets and badges remain safely bound to the VerusID.
3. **Re-verify identity.** The citizen proves who they are, using the same method as their original registration tier — a peer vouch (Level 1), a government photo ID (Level 2), or an in-person meeting with an authority (Level 3). This is identical to replacing a lost drivers licence: prove you are you, and get a replacement.
4. **Recover to new keys.** The **recovery authority** reassigns primary authority to a freshly generated key pair. A new physical credential is produced on the spot — new NFC card, new steel plate, or new printed QR code.
5. **Walk out whole.** The citizen's democratic record — every delegation, every badge, every course completion, every vote — is intact. Nothing was lost except the physical token, which has been replaced.

**If the credential was stolen rather than lost**, the Verus Vault time-lock provides an additional safety net: a locked identity cannot be used even with valid keys until an unlock delay expires. The unlock request is public on the blockchain, triggering an alert to the recovery authority, who revokes the identity before the thief can act.

The entire recovery process requires **no technical knowledge, no internet access, and no device ownership** on the citizen's part. A family member or community volunteer can initiate the process on their behalf. The system is designed so that the most vulnerable citizens — those in care homes, those with cognitive impairments, those living in remote areas — have a clear, human-centred path back to full participation.

### Mobile Election Officers

For citizens who **cannot travel** to any polling location — housebound, in nursing homes, in hospitals — **Mobile Election Officers** bring the voting infrastructure to them:

1. The officer carries a **secure, air-gapped offline voting kit**: a tamper-proof tablet, credential scanner, and receipt printer
2. The citizen authenticates with their tangible credential (NFC card, QR plate, wearable)
3. The voting machine verifies the credential locally — **no internet connection required**
4. The citizen casts their vote; the ballot is **cryptographically sealed before the officer can see it**
5. The sealed ballot is transported under **two-party chain of custody** to a verification centre
6. The citizen receives a **physical receipt** with an anonymous tracking number

<div style="break-before: page;"></div>

### Multi-Channel Vote Verification

After voting, *every* citizen — including those with no technology and no mobility — can verify their vote was cast, included, and counted correctly through multiple channels:

| Channel | How it works |
|---|---|
| **Physical receipt** | Anonymous tracking # + cryptographic hash, issued at time of vote |
| **Community kiosk** | Libraries, community centres, government buildings — enter tracking # to confirm |
| **Telephone hotline** | Call in with tracking # for voice confirmation |
| **Printed public ledger** | Anonymous vote hashes posted in government buildings, libraries, newspapers |
| **Mail confirmation** | Post-election letter with tracking #, vote status, and contact for concerns |
| **Home visit** | Election officials or community volunteers bring printed ledger to nursing homes and shut-ins |
| **Braille & large print** | Embossed receipts, oversized verification letters, audio phone line |
| **Trusted proxy** | A designated family member, community advocate, or bipartisan observer checks on your behalf |

<div style="break-before: page;"></div>

### Regulatory Compliance

The platform's digital interfaces comply with **WCAG 2.1 AA** at minimum and aspire toward **WCAG 3.0** as the W3C specification matures. For Ontario deployments, full compliance with the **Accessibility for Ontarians with Disabilities Act (AODA)** and its Integrated Accessibility Standards Regulation is mandatory. Screen readers, keyboard navigation, high-contrast themes, bilingual support (English/French), cognitive simplification, descriptive audio, closed captioning, and sign language avatars (Signapse AI) are all built into the design from day one — not bolted on as an afterthought.

<div style="break-before: page;"></div>

# Part IV — The Architecture

## 13. Technology Stack

LiquidVote is built entirely on proven, open-source, decentralized technology:

| Layer | Technology | Why |
|---|---|---|
| **Blockchain** | [Verus](https://verus.io) (VerusCoin) | L1 identity at consensus level; PBaaS fractal chains; native ZK-SNARKs; quantum resistance; fair launch; no premine; decentralized bridge to Ethereum |
| **Deliberation engine** | [LiquidFeedback](https://liquidfeedback.org) | 10+ years of development; Schulze ranked-choice; phased deliberation; minority voice protection; initiative model |
| **Database** | PostgreSQL with WLC consensus | Unmodified PostgreSQL; ChainifyDB-style consensus-on-effects; write-once-read-many; SQL-99 triggers |
| **Frontend** | Angular / TypeScript + Cordova | Real-time SPA; mobile-ready; WCAG 2.1 / AODA accessible |
| **On-chain indexer** | The Graph | GraphQL indexing of on-chain data for fast frontend queries |
| **Geolocation** | FOAM | Decentralized, crypto-backed location services for jurisdictional geofencing |

<div style="break-before: page;"></div>

## 14. The Five Layers

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily': 'Arial, sans-serif', 'fontSize': '13px', 'fontWeight': 'normal'}}}%%
graph TD
    L5["**Layer 5: Presentation**<br/>Angular SPA · Cordova mobile<br/>WCAG 2.1 / AODA"]
    L4["**Layer 4: LiquidVote Extensions**<br/>Gamified learning · Shadow Parliament<br/>Geofencing · Multi-tier KYC · AI pipeline"]
    L3["**Layer 3: LiquidFeedback Core**<br/>Schulze voting · Phased deliberation<br/>Initiative model · Minority voice"]
    L2["**Layer 2: Distributed Database**<br/>PostgreSQL + WLC consensus<br/>Write-once-read-many · Tamper-evident"]
    L1["**Layer 1: Verus Blockchain**<br/>VerusID · PBaaS sub-chains · ZK-SNARKs<br/>50% PoW / 50% PoS · Quantum resistance"]

    L5 --> L4 --> L3 --> L2 --> L1

    classDef layer5 fill:#4a90d9,stroke:#2c6cb0,stroke-width:2px
    classDef layer4 fill:#8a78a8,stroke:#6e5c90,stroke-width:2px
    classDef layer3 fill:#34a870,stroke:#1e8850,stroke-width:2px
    classDef layer2 fill:#c49858,stroke:#a87c3c,stroke-width:2px
    classDef layer1 fill:#5a7a90,stroke:#3e5e74,stroke-width:2px

    class L5 layer5
    class L4 layer4
    class L3 layer3
    class L2 layer2
    class L1 layer1

    linkStyle 0,1,2,3 stroke:#8a8a8a,stroke-width:2px
```

<div style="break-before: page;"></div>

### The Case for Verus

After evaluating Ethereum, Polygon, Radix DLT, AERGO, BSV, and ICP, the community chose Verus for compelling reasons:

- **Identity at L1:** Unlike Ethereum where identity is a smart contract (hackable, upgradeable, owned), VerusID is a consensus-level primitive — as fundamental as a transaction
- **Fair launch:** No premine, no VC funding, no developer rewards. No entity has outsized influence
- **PBaaS:** Each major vote can launch its own ephemeral sub-chain — purpose-built, lightweight, and disposable after results are archived
- **ZK heritage:** Built on Zcash's zero-knowledge proof system, extended with Verus's own innovations
- **Quantum future-proof:** Falcon-512 post-quantum signatures, ready for the cryptographic landscape of 2050

### Fractal Blockchains — How LiquidVote Scales to a Nation

One of the most common objections to blockchain voting is: *"A single blockchain can't handle the traffic of an entire country."* This objection is correct — and Verus was designed from the beginning to solve it.

#### The Internet Analogy

The Internet does not run on one server. Billions of people access millions of websites, and no one has ever suggested making one server faster to handle them all. Instead, we simply add more servers — each running independently, yet all connected.

Most blockchain projects ignore this lesson. They try to build one chain that does everything — and inevitably hit a wall. Transaction fees spike, processing times grow, and users suffer. The industry's attempted fixes (Layer 2 networks, sidechains, centralized validators) trade away the very properties that make blockchain trustworthy: decentralization and security.

Verus takes the Internet's approach: **scale out, not up.**

#### Public Blockchains as a Service (PBaaS)

Verus introduces **PBaaS** — Public Blockchains as a Service — a mechanism that allows anyone to launch a fully independent, purpose-built blockchain that inherits all of Verus's capabilities: identity, privacy, security, and cross-chain communication.

Think of it this way:

- The **main Verus chain** is like the backbone of the Internet — always running, always secure, always there
- A **PBaaS chain** is like a dedicated server spun up for a specific purpose — with its own capacity, its own participants, and its own lifecycle
- When the purpose is fulfilled, the chain can be **archived and abandoned** — like decommissioning a server after an event is over

There is **no upper limit** to how many PBaaS chains can exist simultaneously. Each one operates in parallel, with its own bandwidth, its own validators, and its own transaction capacity. A single PBaaS chain can process 75–800 transactions per second. Ten chains running in parallel multiply that capacity tenfold. A hundred chains, a hundredfold.

> *"Rather than thinking of Verus as a single blockchain, it is more appropriate to think of it as a blockchain-based system, one that is rooted in a primary value chain."*
> — Michael J. Toutonghi, *Verus Vision Paper*, 2018

<div class="allow-list-break">

#### Why This Matters for Voting

Imagine a national referendum in Canada — 30 million eligible voters, all casting ballots within a 12-hour window. On a single blockchain, this would be impossible. Even a single PBaaS chain — at 75–800 transactions per second — could not reliably absorb that load with acceptable headroom. But Verus was built for exactly this problem: **you don't run one chain — you run hundreds.**

1. **Before the vote:** LiquidVote launches a **fleet of parallel voting chains** — one per federal riding (338 chains) plus one **tally chain** that aggregates results. Each chain launch is a protocol-level operation (no coding required) costing 10,000 VRSC, paid from the platform's operating fund (see §17). Each riding chain is pre-configured with a voter whitelist derived from VerusID jurisdiction claims, so voters are automatically routed to the correct chain.

2. **During the vote:** Each voter connects to their riding's chain via the mobile app's **light client** (Electrum-mode — no full node required). Their ballot is recorded as a zero-knowledge proof transaction on that local chain. **Voters never pay gas fees or hold cryptocurrency** — the platform absorbs all transaction costs on their behalf (see [§20 Known Gaps](#20-known-weaknesses--open-gaps--an-honest-assessment)). Each riding chain is secured by a combination of (a) infrastructure nodes that mine and stake, and (b) voter balances delegated to a **non-custodial staking pool** — voters economically back the consensus without running full nodes themselves (see §17 for the staking pool model). With ~100,000 voters per riding and even a conservative 75 TPS, each chain can absorb its entire electorate in under 25 minutes. All 338 chains run in parallel, with fully independent bandwidth — no riding's vote can congest another.

3. **After the vote:** Each riding chain independently computes its local result and posts it as a **cross-chain transaction** to the tally chain. For a simple yes/no referendum, this is a vote count. For ranked-choice elections (Schulze method), each riding posts its **pairwise preference matrix** — these matrices are additively decomposable, so the tally chain sums them to produce the exact same national result as if all ballots had been counted on a single chain. The tally chain publishes the final result, archives all data to the permanent database, and posts a **single 32-byte notarization** to the LiquidVote chain — which in turn is notarized to the main Verus chain. Every riding chain is then abandoned; the data lives in the archive, the proof lives on-chain, and the result is permanently verifiable.

</div>

> *"We like to think that — on a Verus autochain — a 51% attack is called winning a poll."*
> — Verus Vision Paper

This quote captures something profound: on a riding's voting chain, the legitimate electorate of that riding *is* the majority. The system doesn't just protect against election fraud — it makes the democratic majority inherently stronger than any attacker, at *every* level of the hierarchy.

#### Fractal Scaling — Chains Within Chains

The word "fractal" is not metaphorical. Just as a PBaaS chain can be launched from the main Verus chain, PBaaS chains can themselves launch sub-chains. This creates a tree-like structure that mirrors LiquidVote's jurisdictional hierarchy:

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily': 'Arial, sans-serif', 'fontSize': '13px', 'fontWeight': 'normal'}}}%%
graph TD
    subgraph L1["Main Verus Chain"]
        subgraph L2["LiquidVote National Chain"]
            subgraph L3_fed["Federal Referendum Tally"]
                R1["Riding-001<br/>Avalon, NL"]
                Rdots["· · ·"]
                R338["Riding-338<br/>Yukon"]
            end
            subgraph L3_on["Ontario Provincial"]
                TO["Toronto Municipal"]
                OT["Ottawa Municipal"]
            end
            subgraph L3_bc["BC Provincial"]
                VA["Vancouver Municipal"]
            end
        end
        Other["Other PBaaS chains<br/>DeFi, other nations"]
    end

    style L1 fill:#5888a833,stroke:#3c6c904D,stroke-width:2px
    style L2 fill:#5888a866,stroke:#3c6c908C,stroke-width:2px
    style L3_fed fill:#5888a8A6,stroke:#3c6c90CC,stroke-width:2px
    style L3_on fill:#5888a8A6,stroke:#3c6c90CC,stroke-width:2px
    style L3_bc fill:#5888a8A6,stroke:#3c6c90CC,stroke-width:2px

    classDef L4 fill:#5888a8,stroke:#3c6c90,stroke-width:2px
    classDef other fill:#8a78a8,stroke:#6e5c90,stroke-width:2px

    class R1,Rdots,R338,TO,OT,VA L4
    class Other other
```

Each level of this tree is fully independent in bandwidth and processing. A Toronto municipal vote does not compete for resources with a federal referendum. Riding 001 in Newfoundland does not compete with Riding 338 in Yukon. A community association poll does not slow down a provincial election. They all run simultaneously, on their own chains, with their own validators.

#### Cross-Chain Communication — Trustless and Provable

All these independent chains need to communicate: a municipal result feeds into a provincial rollup; a federal referendum result is archived permanently. Verus solves this with **notarizations** — cryptographic proof points that allow any chain to verify the state of any other chain without trusting a middleman.

The mechanism works like this:

- Each PBaaS chain is periodically **notarized** onto its parent chain by the decentralized network of Verus miners and stakers
- A notarization is a compact proof (as small as 32 bytes) that mathematically attests to the complete state of the child chain at a given moment
- Anyone with the notarization can verify any data from the child chain — without needing the child chain to still be running
- This extends all the way up to the main Verus chain, which itself can be notarized to external networks

This means that even after a voting chain is abandoned, its results remain **permanently provable**. The data lives in the archived database; the proof lives on the main chain. Together, they form an unbreakable record — one that can be verified by anyone, forever, using nothing more than a 32-byte number.

#### The DeFi Connection — Why Protocol-Level Finance Matters

Readers may wonder: why does a democracy platform need decentralized finance (DeFi)? The answer is sustainability and sovereignty.

LiquidVote's self-funding model relies on Verus's protocol-level financial capabilities:

- **Mobile mining:** Citizens can mine VRSC on their phones, funding platform operations without taxes or donations. However, Verus's VerusHash 2.2 algorithm is CPU-intensive: mining saturates all available processor cores, rendering the device effectively unusable for other tasks during active mining. In practice, this means mining would occur on **dedicated idle devices** (old phones, Orange Pi boards) or during off-hours (overnight charging), not simultaneously with normal phone use (see [§20 Known Gaps](#20-known-weaknesses--open-gaps--an-honest-assessment))
- **Currency creation:** LiquidVote can create its own currencies and tokens as protocol-level primitives — not fragile smart contracts that can be hacked
- **MEV resistance:** Unlike Ethereum, where block producers can reorder transactions for profit (called "Maximum Extractable Value"), all Verus financial operations are processed in parallel batches, making manipulation mathematically impossible
- **Ethereum bridge:** A trustless, non-custodial bridge connects Verus to Ethereum and all ERC-20 tokens, enabling donations, grants, and interoperability with the broader crypto ecosystem — without any centralized intermediary

Critically, Verus's DeFi capabilities are **built into the protocol itself** — not coded as smart contracts on top. This means they are secured by the same miners and stakers who secure the blockchain, not by application-level code that can contain bugs or be exploited. Over \$500 million in on-chain DeFi volume has been processed since 2023, with zero smart contract hacks — because there are no smart contracts to hack.

<div style="break-before: page;"></div>

#### The Blockchain Trilemma — Solved

The blockchain industry has long held that you must choose two of three: **scalability**, **decentralization**, or **security**. Verus rejects this framing:

- **Scalability** is achieved through unlimited PBaaS chain deployment — adding capacity by adding chains, not by overloading one
- **Decentralization** is natural because mining works on CPUs and mobile phones (no expensive ASICs), staking has no minimum balance, and anyone can run a full node on a Raspberry Pi or Orange Pi
- **Security** is layered: hybrid 50% Proof-of-Work / 50% Proof-of-Stake consensus, provably resistant to 51% hash attacks, with all operations secured at the protocol level

For LiquidVote, this means the platform can serve the entire population of Canada — or eventually the world — without ever compromising on the properties that make it trustworthy.

### Home-Hosted Resilience

In production, LiquidVote nodes run **in private homes** — not in data centers owned by companies that can be served with court orders. The quantified analysis is clear:

- **10 nodes:** trivially vulnerable to coordinated seizure
- **50 nodes across 8 provinces:** costly to attack but feasible
- **200 nodes across 10 provinces + international:** politically impractical to seize simultaneously — raiding 200 homes triggers public backlash
- **1,000+ nodes nationwide + international fallback:** effectively unstoppable — no government has ever shut down a network of this size

The target is 200+ infrastructure nodes by production launch, growing to 1,000+ at maturity, plus 5–50 international nodes outside Canadian jurisdiction as a permanent fallback. Temporary cloud resources (e.g., Digital Ocean) spin up only for surge capacity during nationwide referendums, then disappear.

Each infrastructure node simultaneously mines (PoW, merge-mining up to 22 chains), stakes (PoS on LiquidVote and voting chains), runs the distributed database, and serves the web application. A modern desktop or single-board computer (Orange Pi 5, Intel NUC) in a closet is sufficient. Monthly cost per node: ~\$10–20 for electricity and internet.

<div style="break-before: page;"></div>

<div class="keep-together">

## 15. Security & Resilience

If civic elections can be hacked or gamed, the trust of the entire ecosystem is destroyed. LiquidVote treats security not as a feature to be bolted on, but as an architectural principle baked into every layer. This section summarizes the threat model and the attack surface philosophy that inform every design decision.

### 15.1 Attack Surface Philosophy

Traditional e-voting systems fail because they layer application-level security on top of general-purpose infrastructure — firewalls around databases, TLS around APIs, access control around admin panels. Each layer adds complexity, and complexity is the enemy of security.

LiquidVote takes a different approach: **minimize the attack surface by using native atomic blockchain operations for every security-critical function.** Verus provides identity, voting, currency, and cross-chain verification as protocol-level primitives — secured by the same miners and stakers who secure the blockchain itself, not by application code that can contain bugs or be exploited. Over \$500 million in on-chain DeFi volume has been processed since 2023, with zero exploits — because there are no smart contracts to exploit.

This is a deliberate rejection of the Ethereum model, where critical primitives (tokens, identity, governance) are implemented as smart contracts running on a general-purpose VM. That approach has resulted in billions of dollars in losses from re-entrancy attacks, flash loan exploits, and bridge hacks. Verus's Smart Transactions execute at L1 consensus: all inputs, outputs, cross-chain imports, and conversions are validated by the full network, not by application-layer code.

**The principle:** Every operation that could compromise election integrity must be handled by a protocol-level primitive, not by application logic. Where application logic is unavoidable (deliberation UX, delegation visualization, learning gamification), it operates on non-security-critical data backed by a chain-anchored distributed database with write-once semantics.

### 15.2 Threat Model

<table class="security-table">
<tr><th>Threat</th><th>Mitigation</th></tr>
<tr><td><strong>Sybil attack (sock puppets)</strong></td><td>Multi-tier KYC + Verus L1 identity uniqueness + one-person-one-vote enforcement</td></tr>
<tr><td><strong>Voter coercion</strong></td><td>Secret ballot via ZK proofs; decoy ballot mechanism (TBD)</td></tr>
<tr><td><strong>51% attack</strong></td><td>Verus hybrid PoW+PoS; on ephemeral voting chains with worthless native tokens, the only incentive to attack is vote manipulation — no financial reward</td></tr>
<tr><td><strong>Government shutdown</strong></td><td>Home-hosted nodes; no single cloud provider; 200+ nodes across 10+ provinces + international fallback (see §14)</td></tr>
<tr><td><strong>Credential theft</strong></td><td>Delegation grace periods; VerusID multisig key recovery; vaulting; revocable IDs</td></tr>
<tr><td><strong>De-anonymization</strong></td><td>ZK proofs; metadata minimization; no central log of voter-to-ballot mappings</td></tr>
<tr><td><strong>Database tampering</strong></td><td>WLC consensus; write-once semantics; Merkle proofs; blockchain-anchored proof points</td></tr>
<tr><td><strong>Dead person voting</strong></td><td>Liveness bit; coroner's office multisig attestation</td></tr>
<tr><td><strong>History rewriting</strong></td><td>WORM database; 32-byte proof points permanently on main Verus chain; archived database independently verifiable</td></tr>
<tr><td><strong>DDoS</strong></td><td>Distributed architecture; node diversity; surge cloud capacity; no single point of failure</td></tr>
<tr><td><strong>Assisted voting tampering</strong></td><td>Voter-generated ZKP commitments before officer handoff; 2-party chain of custody; tamper-evident seals</td></tr>
<tr><td><strong>Credential theft (physical VDC)</strong></td><td>Multi-factor auth (biometric + PIN); one-time-use tokens; tamper-resistant NFC chips; credential expiration</td></tr>
<tr><td><strong>Bridge / AMM exploit</strong></td><td>Verus cross-chain protocol is non-custodial (no identity holds custody during transfer); bridge optional on ephemeral chains; currency configuration under active deliberation</td></tr>
<tr><td><strong>MEV / front-running</strong></td><td>Verus processes conversions in parallel batches, making transaction reordering for profit mathematically impossible</td></tr>
</table>

### 15.3 Trust Boundaries

The system's trust model is rooted in Verus L1 consensus. From there, trust flows through three channels:

1. **LiquidVote@ namespace authority** — controls who can issue voter credentials under the LiquidVote identity namespace. This is the single most critical administrative key and must be protected with multisig and vaulting.
2. **KYC partners** — attest to real-world identity (government ID verification, biometric liveness). These are trusted to not issue false attestations but are not trusted with vote data.
3. **The voter themselves** — holds their own VerusID with self-sovereign key management. No central authority can vote on their behalf or revoke their credential without multisig consensus.

No single entity — not LiquidVote, not Verus, not any government — can unilaterally alter a vote, forge an identity, or rewrite election results. This is enforced by cryptographic protocol, not by policy.

</div>

<div style="break-before: page;"></div>

# Part V — The Road Ahead

## 16. Phased Delivery

LiquidVote will be built and deployed in five phases over approximately 24 months:

### Phase 1 — Foundation (Months 1–4)
- [x] LiquidFeedback running in containerized environment
- [ ] VerusID authentication bridge
- [ ] Basic Angular frontend with issue browsing
- [ ] Verus testnet integration
- **Milestone:** A small team can create identities, browse issues, and deliberate

### Phase 2 — Core Features (Months 5–8)
- [ ] Jurisdiction hierarchy (federal → provincial → municipal)
- [ ] Topic-based delegation with visualization
- [ ] Learning system MVP (3 foundational courses)
- [ ] Shadow Parliament feed (federal bills)
- **Milestone:** A political party or municipality can pilot the platform

### Phase 3 — Decentralization (Months 9–12)
- [ ] Multi-node home deployment (10–20 infrastructure nodes)
- [ ] 10–50 dedicated mining devices in LiquidVote mining pool
- [ ] WLC database consensus layer
- [ ] ZK secret ballot prototype
- [ ] Mobile app with Verus mining on dedicated devices
- **Milestone:** The platform runs on decentralized infrastructure with provably secret ballots

### Phase 4 — Scale (Months 13–18)
- [ ] PBaaS ephemeral voting chains
- [ ] Full gamification tree (20+ courses)
- [ ] Provincial + municipal bill feeds
- [ ] 50–200 infrastructure nodes across 8–10 provinces + 5–10 international
- [ ] 100–500 dedicated mining devices in mining pool
- [ ] ≥100 active PoW miners during referendum (merge-mining 22-chain bands)
- [ ] Voter Gas Faucet + non-custodial staking pool operational for all public voters
- [ ] First GaaS clients: 3–5 private orgs on dedicated chains
- [ ] Comprehensive stress testing (SmallBank, TPC-C, Chaos Monkey, faucet load, chain isolation)
- **Milestone:** Minimum viable censorship resistance achieved; GaaS revenue active; ready for constituency-scale deployment

### Phase 5 — Production (Months 19–24)
- [ ] Public launch
- [ ] Government-level KYC integration
- [ ] 200–1,000 infrastructure nodes across all 13 provinces/territories + 20–50 international
- [ ] 500–2,000 dedicated mining devices
- [ ] Complete bilingual (English/French) support
- [ ] Independent security audit
- **Milestone:** LiquidVote is available to all Canadians with strong censorship resistance

<div style="break-before: page;"></div>

## 17. Funding & Sustainability

LiquidVote is designed to be **free for all citizens, forever.** The platform sustains itself through **six complementary revenue streams** — no single stream must carry the entire burden. The model was originally designed around five streams for occasional federal referendums; it was subsequently extended with a sixth stream (GaaS-Government) and three structural innovations to support continuous multi-level governance across all three levels of Canadian government.

### Infrastructure Requirements

A national-scale governance platform requires real hardware in real homes. The numbers are concrete:

| Phase | Infrastructure Nodes (24/7) | Mining Devices | Provinces Covered | Censorship Resistance |
|-------|---------------------------|---------------|-------------------|----------------------|
| Alpha | 3–5 | 0 | 1–2 | None (lab) |
| Beta | 10–20 | 10–50 | 3–5 | Minimal |
| Scale | 50–200 | 100–500 | 8–10 + international | **Minimum viable** |
| Production | 200–1,000 | 500–2,000 | 13 + 20–50 international | **Strong** |
| Maturity | 1,000–5,000 | 2,000–10,000 | 13 + 100+ international | **Sovereign-grade** |

**Why these numbers work:** Each PoW miner can merge-mine up to 22 PBaaS chains simultaneously without splitting hash power. A national referendum with 339 chains (338 ridings + 1 tally) requires a theoretical minimum of 16 miners (339 ÷ 22). With 5× redundancy, 78 miners provide robust coverage. At 200+ infrastructure nodes — each of which mines *and* stakes — the PoW side is well-covered. The PoS side is secured by those same infrastructure nodes, which also operate a **non-custodial staking pool** for voters. Since the mobile app runs a Verus light client (Electrum-mode) that cannot stake directly, voter balances are delegated to the pool via VerusID authority — voters retain full spending control of their funds while infrastructure nodes provide the full-node staking service. Voters still earn PoS rewards proportional to their delegated stake, preserving the economic incentive. The more voters participate, the more collective stake backs the chain — but the actual PoS consensus is performed by the geographically distributed infrastructure nodes.

For censorship resistance: no government has ever successfully shut down a network with 1,000+ geographically distributed nodes. At 200 nodes across 10 provinces plus international fallback nodes, simultaneous seizure becomes politically toxic and logistically impractical.

### Revenue Stream 1: Voting Chain Treasury Allocations

When LiquidVote launches voting chains, the chain economics include a transparent treasury allocation — the same mechanism used by Zcash (20% development fund), Dash (10% treasury), and Decred (10% treasury). These percentages are publicly defined at chain launch before any participant joins:

| Recipient | Share | Purpose |
|---|---|---|
| Staking pool (voters + infra nodes) | ~80% | Distributed to voters proportional to delegated stake; infra nodes earn a pool-operator fee |
| LiquidVote operating fund | ~15% | Platform infrastructure, development, elections |
| Content creator fund | ~5% | Compensates courseware authors |

The ~80% staker share is further subdivided by the **delegation reward mechanism** (see §9): voters who delegate pay 25% of their staking-pool reward up the delegation chain with geometric decay — the direct delegate earns the most, each subsequent hop halves the amount. Voters who vote directly keep 100% of their staker share. This delegation reward is not an additional cost — it is a redistribution *within* the 80% staker allocation, creating a financial incentive for civic leadership without reducing the platform's operating fund or content creator shares.

This is **not a tax** — it is a publicly disclosed service fee built into the chain definition. Voters choose to participate knowing the terms. During a national referendum, the 15% treasury share across 339 chains generates meaningful revenue that partially offsets the 3,390,000 VRSC chain launch cost.

### Revenue Stream 2: Dedicated Mining Pool

LiquidVote operates a Verus mining pool for dedicated devices — *not* everyday smartphones.

| Recipient | Share | Purpose |
|---|---|---|
| Device owner's wallet | ~70% | Incentive to keep mining |
| LiquidVote operating fund | ~20% | Platform operations |
| Content creator fund | ~10% | Courseware authors |

**Critical resource caveat (unchanged):** Verus's VerusHash 2.2 algorithm saturates all CPU cores during mining — the device cannot be used for anything else. The Verus community uses CellHasher rigs (old phones with screens removed), Orange Pi 5 boards, and retired desktops as dedicated mining devices. Mining and voting are **separate activities on separate devices.** The "mine while you vote" framing is retired.

At 1,000 dedicated devices earning around \$0.40 per day each to the operating fund, mining generates ~\$146K/year. At 5,000 devices: ~\$730K/year.

### Revenue Stream 3: LiquidVote Chain Staking

The persistent LiquidVote chain runs 24/7 with its own block rewards. Infrastructure node operators stake on this chain, and the same 80/15/5 treasury split applies. This provides continuous baseline revenue independent of voting activity.

### Revenue Stream 4: Private Governance-as-a-Service (GaaS)

Political parties, unions, cooperatives, professional associations, corporate boards, and NGOs pay for managed LiquidVote deployments on **their own dedicated PBaaS chains** — completely separate from public governance infrastructure. Private chains consume zero public capacity; guaranteed resource isolation is enforced by the PBaaS architecture itself.

Pricing is tiered by organization size:

| Tier | Org Size | Annual Fee | Per-Event Fee |
|------|----------|-----------|---------------|
| Community | < 1,000 members | \$5K–15K | \$2K–5K |
| Professional | 1,000–10,000 | \$25K–75K | \$5K–15K |
| Enterprise | 10,000–100,000 | \$75K–250K | \$15K–50K |
| National | 100,000+ | \$250K–1M | Negotiated |

Every tier includes: a dedicated PBaaS chain, the full LiquidVote + LiquidFeedback platform, VerusID-based identity for members, ZK secret ballot, and automatic voter gas faucet (same mechanism as public, funded by the org). Blain Cellars has offered to pitch to the United Conservative Party and People's Party of Canada.

This is the primary mechanism that funds free public democracy. **Private organizations cross-subsidize public governance.** The model is analogous to how commercial licences fund public services — but here, private organizations get genuinely useful governance infrastructure in return.

### Revenue Stream 5: Grants & Community Funding

Civic technology grants (Knight Foundation, Mozilla Foundation, CIRA), Verus community fund, and traditional donations. This is the bootstrapping stream — essential in years 0–2, diminishing as self-sustaining streams mature.

### Revenue Stream 6: GaaS-Government (Municipalities Only)

Municipalities — and only municipalities — are treated as GaaS-Government *customers*. Cities already spend \$2–\$15 per voter on municipal elections and \$50K–\$500K/year on digital engagement tools. LiquidVote offers the same governance infrastructure used at the federal level but funded by the municipality — identical architecture to GaaS-Private (§8.10), with the same isolation guarantees and the same product.

**Why municipalities only?** Provincial and federal governments are not GaaS customers. Accepting provincial or federal funding would compromise the platform's independence — the very governments whose legislation LiquidVote's Shadow Parliament scrutinizes cannot also be paying customers. Provincial and federal governance chains are funded by LiquidVote's own revenue streams (Streams 1–5). Municipalities are different: they are close-to-citizen service providers purchasing a tool for participatory budgeting, public consultations, and council engagement — not parties to the federal or provincial legislative process that the Shadow Parliament monitors.

| Tier | Population | Annual Fee | Per-Event Fee |
|------|-----------|-----------|---------------|
| Small Town | < 10,000 | \$3K–8K | \$1K–3K |
| Mid-City | 10,000–100,000 | \$10K–30K | \$3K–8K |
| Major City | 100,000–500,000 | \$30K–80K | \$8K–20K |
| Metro | 500,000+ | \$80K–200K | \$20K–50K |

**The critical distinction:** Government-as-customer is not government-as-funder. A municipality purchasing LiquidVote is buying a product, like buying Microsoft 365 — no strings attached, no influence on platform rules, no access to other jurisdictions' data. The platform's independence is preserved. At moderate municipal adoption (200 of 3,500 Canadian municipalities = 5.7%), this stream generates \$1M–\$6M/year — making continuous multi-level governance financially viable.

### The Charity:Water Principle

Inspired by the charity:water model: **all end-user-facing resources are free.** Infrastructure and operating costs are funded by treasury allocations, mining, and GaaS — so that no citizen ever faces a paywall to participate in their own democracy.

### Delegation Rewards: Incentivizing Civic Leadership

Beyond the six organizational revenue streams, LiquidVote includes an economic incentive for **individual delegates**. When a voter delegates, 25% of their staking-pool reward flows up the delegation chain with geometric decay — the direct delegate earns the most, and each subsequent hop halves the amount (see §9 for details). This creates a "lightweight version of running for office" where accumulating delegations provides proportional financial reward without requiring campaign fundraising. Delegation rewards are not an organizational revenue stream — they flow between individual citizens — but they are a critical part of the platform's economic design that ensures delegates have a tangible reason to serve their community responsibly.

### How Voters Earn Rewards — Without a Government Handout

A frequently asked question: if voters' balances help secure the voting chain, how do they get the native tokens in the first place — without buying cryptocurrency and without taxpayer funding?

The answer is elegant: **the voting chain pays for itself.** When a riding chain is launched (costing 10,000 VRSC from the operating fund), the Verus protocol generates block rewards in the chain's native currency. Infrastructure nodes bootstrap PoS during the first few hours. When voters connect, the app automatically receives a micro-grant (~0.01 native units) from the operating fund's Voter Gas Faucet — enough for 100+ transactions. The app then delegates the voter's balance to a **non-custodial staking pool** operated by LiquidVote's infrastructure nodes. The voter's private keys never leave their device — only staking authority is delegated via VerusID, meaning the voter retains full spending control at all times. The infrastructure nodes perform the actual PoS consensus (which requires a full node), and the voter earns PoS rewards proportional to their delegated stake — rewards that quickly exceed the initial faucet grant. The voter sees none of this complexity — they see a clean civic interface: tap to join, read the issue, vote.

The faucet is trivially cheap: for a national referendum, total faucet cost is ~339,000 native units against a treasury share of 10,251,360 — the faucet consumes just 3.3% of what the chains generate. No government money, no ICO, no token sale. The operating fund is fueled by GaaS revenue from private organizations, mining pool contributions, LiquidVote staking, and treasury allocations — all earned from providing useful services to willing participants.

<div class="keep-together">

### Public/Private Chain Separation

Private organizations — political parties, unions, cooperatives, corporations — use LiquidVote for their own governance on **their own dedicated PBaaS chains**, completely separate from public governance infrastructure. Even during peak private-org voting, not a single byte of bandwidth is diverted from public chains. This is not a software policy — it is enforced by the PBaaS architecture itself, where each chain is a fully independent blockchain.

Private GaaS revenue cross-subsidizes free public democracy. The model: organizations pay for useful governance infrastructure; that revenue funds the operating fund that launches public voting chains and runs the voter gas faucet. No government handout required.

</div>

<div style="break-before: page;"></div>

## 18. Legal Framework & Privacy

### Operating Within Canadian Law

LiquidVote is not a revolutionary act — it is a civic tool. Every design decision is made with an explicit principle: **operate alongside existing government, never in opposition to it.** The project's "shadow parliament" features are advisory polling, not election engineering, until formal legislative adoption occurs.

The legal architecture draws on emerging DAO law:
- **"Code Deference" bylaws:** Corporate bylaws that explicitly recognize on-chain governance actions as valid corporate decisions — a concept developed in the *Firm Protocol* academic paper and explored with Toronto lawyer Andres Dovale (StinkyPinky) and the LexDAO community.
- **Wyoming DAO Act** structures serve as reference models, while acknowledging jurisdictional limitations for a Canadian entity.
- The **CFTC's Ooki DAO enforcement action** — which treated a DAO as a legal person for regulatory purposes — demonstrates that ignoring legal structure is not an option. LiquidVote will have a formal legal entity.

<div style="break-before: page;"></div>

### No Backdoors — Ever

LiquidVote's encryption and identity architecture contains **no backdoors, tracing keys, master keys, or skeleton keys at any layer.** This is a non-negotiable design principle, regardless of future legislation:

> *"NO BACK DOORS FOR LIQUIDVOTE. Period."*
> — LukaBloomRox, June 2024

This position was informed by direct analysis of Canada's Bill C-26 (which sought secret backdoor powers for government networks), the UK's Online Safety Bill (which pushed for encryption abolishment), and the lessons of the NSA/Snowden revelations. The project employs **quantum-resistant cryptography** at multiple layers: the Verus protocol itself uses **Falcon-512 post-quantum signatures** (a NIST-selected lattice-based standard) for VerusID identity operations, while the broader post-quantum ecosystem (Kyber key encapsulation, Dilithium signatures — see openquantumsafe.org) provides the roadmap for additional encryption layers as they mature. Today's encrypted votes will remain secure against tomorrow's quantum computers.

### Government Credential Integration

LiquidVote has actively pursued integration with government-issued digital credentials at all three levels — federal (User-Centric Verifiable Digital Credentials initiative, github.com/canada-ca/ucvdcc), provincial (BC Wallet, Ontario Digital ID), and municipal (City of Ottawa). As of 2024, government cooperation has been minimal. The fallback strategy: partner with a reputable KYC provider for identity verification, while remaining ready to integrate government credentials the moment they become available.

<div style="break-before: page;"></div>

## 19. Governance of the Platform Itself

A platform for liquid democracy must itself be governed by liquid democracy. LiquidVote will use its own tools to:

- Propose and vote on platform feature changes
- Approve courseware additions and modifications
- Allocate treasury funds
- Resolve disputes about content moderation
- Amend its own constitution

Only citizens who have achieved **Level 4 — Governance Contributor** status (by completing the platform governance course and maintaining sustained participation) can propose constitutional changes to LiquidVote itself. This ensures that those who shape the platform understand it deeply.

<div style="break-before: page;"></div>

## 20. Known Weaknesses & Open Gaps — An Honest Assessment

A white paper that only sells and never doubts is advertising, not architecture. This section documents the hard problems that LiquidVote has not yet solved. We owe this honesty to potential contributors, funders, and — most importantly — to the citizens who would trust this system with their democratic voice.

Several community members have raised pointed and constructive critiques over the project's history. We take them seriously here.

### 20.1 The Gas Cost Problem

**The problem:** Every vote on a blockchain costs gas — a tiny transaction fee. LiquidVote's founding principle is that **citizens never pay to vote.** These two facts must be reconciled.

**Current answer:** The voting chain pays for itself through a self-funding loop:

1. **Chain launch seeds the economy.** When LiquidVote launches a riding chain (10,000 VRSC), the Verus protocol generates block rewards in the chain's native currency — this is math, not money. No government grant required.
2. **Infrastructure nodes bootstrap PoS.** During the first few hours, infrastructure node operators stake on the chain and validate initial blocks. The chain is live before the first citizen arrives.
3. **Voter Gas Faucet.** When a verified voter connects, the app automatically requests a micro-grant (~0.01 native units) from the operating fund's Voter Gas Faucet — enough for 100+ transactions at 0.0001 per tx fee. The voter sees none of this.
4. **Auto-stake amplifies the grant.** The app immediately stakes the voter's balance. Within hours, PoS rewards exceed the initial faucet grant. The voter's staking balance compounds silently.
5. **Treasury replenishment.** 15% of all block rewards flow back to the operating fund, which funds the faucet. Total faucet cost: <0.5% of chain output — trivially self-sustaining.

For a national referendum with 30 million votes across 339 chains: total faucet cost is ~339,000 native units, while treasury share is 10,251,360 native units — the faucet consumes just 3.3% of treasury revenue. Chain launch costs (10,000 VRSC × 339 chains) remain the dominant expense, partially offset by the treasury allocations.

The voter never touches cryptocurrency. The app presents a clean civic interface: tap to join, read the issue, deliberate with fellow citizens, delegate if you choose, cast your ballot, see confirmation. Behind the scenes: wallet management, gas allocation, staking, and transaction signing happen automatically. The voter experience is indistinguishable from a modern civic engagement app — except with real cryptographic integrity.

**Remaining gap:** The platform wallet must be pre-funded before any election. This is a hard dependency on the funding model (§20.2) being solved.

### 20.2 Funding Model: Quantified but Unproven

**The problem:** As Kyle Kemper stated during the April 2024 X-Space: *"There's no funding. No dollars have been used as fuel."* Community members asked: *"Who would want to invest in it and why?"*

**What has changed since those critiques:** The funding model is now quantified across five revenue streams (§17), with conservative and optimistic projections:

| Revenue Stream | Conservative | Optimistic |
|----------------|-------------|-----------|
| LiquidVote chain treasury (continuous) | \$30K/year | \$100K/year |
| Mining pool (500–5,000 devices) | \$73K/year | \$730K/year |
| GaaS — private orgs (3 Community + 2 Professional) | \$115K/year | \$525K/year |
| GaaS — enterprise tier (0–2 clients) | \$0/year | \$500K/year |
| Grants & donations | \$50K/year | \$200K/year |
| Voting chain treasury (4 events/year) | \$50K/year | \$200K/year |
| **Total** | **\$318K/year** | **\$2.255M/year** |
| **Total WITHOUT grants** | **\$268K/year** | **\$2.055M/year** |

Against estimated annual operating costs of \$320K–740K CAD, the conservative estimate approaches minimum operations and the optimistic estimate provides strong margin. The GaaS model — where private organizations pay for governance on their own dedicated PBaaS chains, cross-subsidizing free public democracy — is a materially larger opportunity than flat institutional licensing because it serves political parties, unions, cooperatives, professional associations, corporate boards, and NGOs.

<div class="keep-together">

**What remains unproven:**
- No GaaS client has signed a contract (Blain Cellars has offered to pitch to UCP and PPC, not closed)
- The mining pool has zero devices today — the revenue projection assumes successful recruitment of 500–5,000 device operators
- Treasury allocations on voting chains depend on a functioning multi-chain referendum system that has not been built
- All crypto-denominated revenue depends on VRSC maintaining sufficient market value
- The bootstrap problem remains: building the platform requires funding, but generating revenue requires a functioning platform
- The voter gas faucet mechanism (§20.1) is theoretically sound but has not been tested on a live PBaaS chain

</div>

**Our updated assessment:** The funding gap is narrower than it was. The six-stream model is materially stronger than "mobile mining alone," because it diversifies risk across streams that scale differently (GaaS-Private scales with organizational adoption, GaaS-Government scales with municipal adoption, mining scales with device count, treasury scales with voting activity). The cross-subsidy model — where private organizations and municipal governments fund public democracy by paying for their own governance infrastructure — is a genuinely new revenue opportunity with a broad addressable market. The weakest link is the bootstrap phase (Year 0–2), which still depends on grants, volunteer labor, and the first GaaS client. The model's viability hinges on three assumptions: (1) Blain Cellars or similar contacts deliver at least one paying GaaS client, (2) the Verus community continues to grow and VRSC maintains meaningful value, and (3) at least 500 people are willing to dedicate a device to mining. None of these are guaranteed. **The funding model is now concrete and plausible, but it remains untested.**

**Sustainability verdict (added after business evaluation):** Grants (Stream 5) are a **bridge, not a life-support machine.** Without any grant revenue, Streams 1–4 and 6 (protocol-generated + earned: treasury allocations, staking, mining, GaaS-Private, GaaS-Government) produce more than enough revenue to sustain operations at every scale. At the pilot stage (Scenario A), Streams 1–3 produce ~\$153K/year conservatively and GaaS-Private needs to deliver ~\$167K/year to reach the \$320K minimum. At maturity (Scenario C–D), GaaS-Government (\$300K–\$6M/year) becomes the dominant growth engine. **The model does not require perpetual donations — but it does require GaaS (both Private and Government) to achieve moderate market traction. GaaS is not optional; it is the engine that makes continuous multi-level governance self-sustaining.**

<div style="break-before: page;"></div>

### 20.3 Full-Scale Governance Cost: From Gap to Plan

**The problem (identified):** The revenue projections (§17) were originally scoped to occasional federal referendums: 339 chains, 14 days, ~4 events/year. But LiquidVote's mission is **continuous governance across all three levels** — federal, provincial, and municipal — including the Shadow Parliament, everyday deliberation, candidate elections, and referendums. The full-scale chain count is vastly larger.

**The raw numbers (before structural innovations):**

| Governance Scope | Chains/Year | Launch Cost (VRSC) | At \$0.50/VRSC |
|-----------------|-------------|-------------------|---------------|
| **Scenario A:** Pilot + 1 federal event | ~350 | 3.5M | \$1.75M |
| **Scenario B:** Multi-level growth (4 prov + 20 municipal) | ~1,183 | 11.8M | \$5.9M |
| **Scenario C:** Maturity (50 cities active) | ~2,542 | 25.4M | \$12.7M |
| **Scenario D:** All 3,500 municipalities | ~20,000+ | 200M+ | \$100M+ (impractical) |

Canada has 13 provinces/territories with ~717 total provincial ridings, ~3,500 municipalities (50+ with populations over 50,000), and city councils voting on hundreds of motions per year. The Shadow Parliament covers all three levels year-round.

**Three structural innovations resolve this gap:**

1. **Three-Tier Voting Architecture** — All data is on-chain, but not every interaction needs its own chain. 75% of activity runs on shared persistent PBaaS chains (Tier 1, multi-tenant, transaction fees only). 20% are weighted deliberations on dedicated persistent chains per jurisdiction (Tier 2, one-time 10,000 VRSC launch). Only 5% — issues that cross a significance threshold in LiquidFeedback's quorum mechanics — trigger an ephemeral PBaaS chain with ZK secret ballot (Tier 3). Chain-sharing heuristics determine when a client outgrows a shared chain and needs a dedicated one. This reduces the chain launch cost by ~99.7% on Tier 1+2.

2. **Participation-Scaled Chains** — The 339-chain riding-sharded model is designed for 30M-voter national referendums. A Shadow Parliament vote with 5,000 participants via delegation needs only 1–5 chains. Provincial events need 10–50 chains. Municipal votes need 1–5. Chain count scales to actual expected participation, reducing per-event costs by 67×–339× for non-national events.

3. **GaaS-Government (Stream 6, municipalities only)** — Municipalities are treated as *customers* purchasing a governance product, not as a cost center subsidized by LiquidVote. Cities pay for their own chain launches, just as private organizations pay for GaaS (§8.10). Provincial and federal governments are explicitly excluded as customers to preserve platform independence. This converts the biggest cost problem (3,500 municipal chain launches) into the biggest revenue opportunity (\$300K–\$6M/year at moderate municipal adoption). Government as customer, not government as funder — the platform's independence is preserved.

<div class="keep-together">

**Revised chain counts after all three innovations:**

| Scenario | LV-Funded Chains (Tier 3 ephemeral) | Persistent Chains (one-time) | City-Funded Chains | Total Ephemeral | LV Cost (VRSC) |
|----------|--------------------------------------|------------------------------|-------------------|-----------------|----------------|
| A (pilot) | 395 | 6 (shared+dedicated) | 0 | 395 | ~4.0M |
| B (growth) | 817 | ~30 | ~200 | ~1,017 | ~8.2M |
| C (50 cities) | 1,712 | ~70 | ~1,000 | ~2,712 | ~17.2M |
| D (200+ cities) | 2,272 | ~200 | ~4,000 | ~6,272 | ~22.8M |

</div>

**The critical financial lever (unchanged):** If voting chains use VRSC as their currency, each chain launch returns ~3× (10,000 VRSC in, 30,240 VRSC treasury return). This transforms chain launches from cost to investment. The VRSC-denominated chain decision remains the single most impactful P0 open question — but the model is now viable even without it.

<div class="keep-together">

**Revised likelihood assessment:**
- **Scenario A (pilot):** Moderate (60–70%) — unchanged, already covered by original model
- **Scenario B (multi-level):** Moderate (50–65%) — improved by GaaS-Gov early revenue
- **Scenario C (50 cities):** Low-moderate (35–50%) — improved by innovations reducing LV-funded chain count by 32% and adding GaaS-Gov revenue
- **Scenario D (200+ cities):** Low (15–30%) — improved from <10%; achievable if GaaS-Gov reaches moderate market traction (200 of 3,500 municipalities = 5.7% adoption)

</div>

**What this means:** The financial model is no longer incomplete. Three structural innovations — three-tier voting (all on-chain via shared/dedicated/ephemeral chains), participation-scaled chains, and GaaS-Government — close the gap between "referendum platform" and "continuous multi-level governance platform." All deliberation and voting data is committed to chain for long-term recoverability and distributed archival — the distributed PostgreSQL layer uses Verus fractal chains as its storage layer. The remaining challenge is execution, particularly GaaS business development, not architecture.

<div style="break-before: page;"></div>

### 20.4 Team Size and Capacity

**The problem:** As a community member stated plainly (May 2024): *"Who is the team? One or two or three maximum people who showed to the working sessions?"* Myles responded: *"Yup."* A two-to-three person volunteer team cannot build, deploy, and maintain a national-scale governance platform.

**What exists today:**
- A dedicated technical architect (Myles Dear / LukaBloomRox)
- A political liaison with real-world deployment contacts (Blain Cellars)
- Periodic contributions from Monkins (Verus expertise) and others
- A substantial body of research, design, and documentation (this white paper among it)

**What does not yet exist:**
- Paid developers
- A UX/UI designer
- A project manager
- Legal counsel on retainer
- A marketing/communications lead

**Our honest assessment:** The project has operated for four years on pure volunteer effort. This is both a strength (no investor pressure, no compromise on principles) and a critical weakness (burnout risk, bus factor of one for core architecture). The next phase requires either significant volunteer recruitment or funding to hire. This critique was fair when it was raised. The white paper now exists; the team does not yet.

<div style="break-before: page;"></div>

### 20.5 The Political Problem

**The problem:** As a community member stated: *"It's not a technical problem, it's a political problem."* Kyle Kemper agreed: *"How do you bring this to market, how do you get adoption?"*

LukaBloomRox personally approached all three levels of Canadian government seeking digitally verifiable credentials. The result: *"Mostly the telephone/email equivalent of 'blank stares.'"* The Canadian government has no incentive to enable a tool that could make its own power more accountable.

**Current strategy:**
1. **Start without government** — Launch with Verus self-sovereign identity and a reputable KYC partner. Government credentials can be integrated later when (if) they become available.
2. **Prove value through polling** — Begin as advisory polling within political parties, riding associations, and municipal councils. Demonstrate that liquid democracy produces better-quality decisions than traditional methods.
3. **Let adoption force recognition** — If hundreds of thousands of Canadians are using the platform for informed civic deliberation, government will find it harder to ignore. The platform doesn't need government *permission* to operate — it needs government *credentials* to achieve full legal standing as an electoral tool.

**Remaining gap:** There is no roadmap for the transition from "popular advisory tool" to "legally recognized voting mechanism." This transition may take decades. The project has explicitly adopted a **100-year horizon**.

### 20.5.1 The Municipal Adoption Problem

Revenue Stream 6 (§17) identifies municipalities as the GaaS-Government growth engine — but this creates a tension with §20.5's "start without government" strategy. Canadian municipalities are creatures of provincial statute. They are structurally risk-averse and culturally conditioned to wait for provincial leadership before adopting novel governance tools. A city clerk considering LiquidVote for participatory budgeting will look first to the province for precedent, guidance, or explicit permission — and find none. Provinces, meanwhile, are explicitly excluded as GaaS customers (to preserve platform independence) and have shown no interest in enabling tools that increase citizen oversight of government.

**The chicken-and-egg problem:** Municipalities wait for provinces to go first. Provinces have no incentive to go first. LiquidVote won't sell to provinces. The path to \$1M–\$6M/year in municipal GaaS revenue may be blocked by institutional inertia before a single city signs.

<div class="allow-list-break">

**Mitigation strategies (honest about their uncertainty):**

1. **Target municipalities that already lead.** Some Canadian cities have adopted participatory budgeting, open-data portals, or digital engagement tools without waiting for provincial permission. Toronto, Montreal, Vancouver, Edmonton, and Kitchener all have civic innovation teams. The first GaaS-Government clients will come from this self-selected cohort of early movers — not from the risk-averse majority.
2. **Enter via advisory use, not infrastructure replacement.** A municipality doesn't need provincial blessing to subscribe to a civic engagement tool any more than it needs permission to use SurveyMonkey. Position GaaS-Government as a consultation and engagement product — participatory budgeting, park design input, community plan feedback — not as an election replacement. This keeps the purchase within the municipal clerk's existing procurement authority.

<div style="break-before: page;"></div>

3. **Build the case from GaaS-Private first.** If a political party, union, or cooperative demonstrates that LiquidVote governance works at scale, the case to a city council becomes "other organizations like yours already use this." GaaS-Private (Stream 4) is the proving ground; GaaS-Government (Stream 6) follows.
4. **Accept that the timeline may be longer than projected.** The revenue model assumes 200 municipalities at maturity. Realistically, municipal adoption may begin with 5–10 early movers and grow slowly over a decade, not a funding cycle. Revenue projections for Stream 6 should be treated as ceiling estimates, not base cases.

</div>

**Bottom line:** The municipal GaaS model is sound in principle but faces an adoption sequencing problem that the revenue projections do not fully account for. The project must be prepared to sustain itself on Streams 1–5 for longer than planned if municipal uptake is slow.

<div style="break-before: page;"></div>

### 20.6 Protocol Selection Without Consensus

**The problem:** Community members noted (May 2024) that Verus was chosen *"largely on [Myles'] own"* and that Kyle Kemper confirmed *"It might be Verus that is the right solution; there might be some other ones."*

**Rebuttal:** This critique was fair in spirit but oversimplified in substance. The Verus selection was not unilateral — it followed Monkins' two-hour deep-dive presentation to the working group (Session 33, January 2023), extensive comparison against Ethereum, Polygon, Radix, AERGO, BSV, and ICP (documented in Appendix B), and a meeting with Verus founder Mike Toutonghi (April 2023). No community member proposed a concrete alternative that satisfied all requirements (L1 identity, PBaaS, ZK-SNARKs, quantum resistance, no premine, no smart contract risk). Cdogg departed partly over protocol disagreement, but his preference (Bitcoin) could not support the project's identity and voting requirements.

That said, Kyle's point stands: the challenge statement should be defined independently of any technology. If a better platform emerges that meets all requirements, the architecture should be portable enough to migrate. This is why LiquidFeedback (the deliberation engine) is blockchain-agnostic — the Verus integration layer is a replaceable component, not a monolithic dependency.

<div style="break-before: page;"></div>

### 20.7 Competitor Landscape

**The problem:** Community members catalogued existing polling solutions (ClearPoll, Vevox, PollEverywhere, etc.) as early as April 2022. The question: *what makes LiquidVote different enough to justify its existence?*

**Answer:** Existing polling tools solve a different (simpler) problem. None of them offer:
- **Liquid democracy** — topic-specific delegation that can be revoked at any time
- **Structured deliberation** — LiquidFeedback's phased initiative model with minority voice protection
- **Self-sovereign identity** — no central authority controls who can participate
- **Blockchain integrity** — provably tamper-proof results, not just a database someone promises not to edit
- **Prerequisite-based qualification** — voters demonstrate understanding before participating in complex governance
- **Secret ballots with public verifiability** — ZK proofs enable both simultaneously

The closest competitors — Decidim, CitizenOS, Loomio — offer deliberation but not delegation, identity, or blockchain integrity. LiquidFeedback offers deliberation and delegation but not secret ballots or decentralized identity. **LiquidVote is the only project attempting to combine all of these properties in a single platform.** Whether it can deliver on that ambition remains to be proven.

<div class="keep-together">

### 20.8 The Sedition Question — Resolved

One of the community's most persistent concerns was that LiquidVote's language risked characterization as sedition. This was debated from Session 5 (June 2022) through mid-2024. The resolution:

- LiquidVote operates **alongside** existing government, not against it
- Initial deployment is as **advisory polling**, not binding elections
- The "shadow parliament" concept is explicitly framed as civic engagement, not governmental replacement
- The project adopted a **100-year horizon** — building a parallel system that earns legitimacy through demonstrated value, not confrontation
- All public communications use cooperative, non-confrontational language

The community's demand for this to be *"officially in writing"* was valid. This white paper serves, in part, as that written commitment.

</div>

---

<div style="break-before: page;"></div>

## 21. Call to Action

> *"This is our opportunity. We can build this new model that simply makes the existing one obsolete."*
> — Kyle Kemper, *CanaDAO: How We Return Power to The People*

LiquidVote needs **you.** Whether you are:

-- **A developer** — Our codebase is open source. We need frontend engineers, blockchain developers, ZK circuit designers, and DevOps specialists. Contribute at [github.com/mdear/liquidvote](https://github.com/mdear/liquidvote).

-- **A teacher** — We are looking for high school civics and political science teachers from across Canada to help author the first generation of civic education courses that will prepare citizens to govern.

-- **A legal expert** — Help us navigate the regulatory landscape so that LiquidVote operates confidently within Canadian law while protecting free expression.

-- **A politician or party organizer** — Pilot LiquidVote within your party, riding association, or municipal council. We have an offer standing from political associations in Calgary eager to deploy.

-- **A funder** — Grants, donations, and Verus community funding all help us reach the next milestone. We operate on the Charity:Water principle — your contribution goes to building, not overhead.

-- **A Canadian** — Sign up at [liquidvote.ca](https://liquidvote.ca), join the community, and start shaping the governance system that your children and grandchildren will inherit.

The system we have was designed before electricity. Let's build one for the age of the internet.

<div style="break-before: page;"></div>

# Appendices

## Appendix A — Glossary

<div class="appendix-table">

| Term | Definition |
|---|---|
| **Liquid Democracy** | A form of delegative democracy where citizens can vote directly or delegate their vote to a trusted representative, on a per-topic basis, with instant recall |
| **LiquidFeedback** | An open-source software platform for liquid democracy, developed by Interaktive Demokratie e.V. (Germany) |
| **Verus / VerusCoin (VRSC)** | A fair-launch, proof-of-work/proof-of-stake cryptocurrency with L1 identity, ZK-SNARKs, and PBaaS |
| **VerusID** | A self-sovereign identity stored at blockchain consensus level on Verus |
| **PBaaS** | Public Blockchains as a Service — Verus's protocol-level mechanism for launching fully independent, purpose-built blockchains that inherit all Verus capabilities. Each chain runs in parallel with its own bandwidth, validators, and lifecycle. There is no upper limit to deployment. |
| **Fractal chain** | A PBaaS chain that itself launches sub-chains, creating a tree-like hierarchy of independent blockchains — mirroring jurisdictional structures like federal → provincial → municipal |
| **Notarization** | A compact cryptographic proof (as small as 32 bytes) posted by decentralized miners/stakers to a parent chain, attesting to the complete state of a child chain. Enables permanent verifiability even after the child chain is abandoned. |
| **Autochain** | The original term from the Verus Vision Paper for PBaaS chains — "automatically instantiated blockchains" that are dynamically created for specific applications like voting |
| **MEV** | Maximum Extractable Value — the profit that block producers can extract by reordering transactions; eliminated in Verus through parallel batch processing |
| **ZK-SNARK** | Zero-Knowledge Succinct Non-Interactive Argument of Knowledge — a cryptographic proof that verifies a statement without revealing the underlying data |
| **Schulze method** | A ranked-choice voting algorithm that uses beatpath analysis to find the Condorcet winner |
| **WLC** | Whatever-Ledger Consensus — a database consensus mechanism that achieves agreement on effects (row states) rather than actions (SQL statements) |
| **WORM** | Write-Once-Read-Many — a data storage policy that prevents history rewriting |
| **W3C Verifiable Credential** | An international standard for expressing credentials (badges, diplomas, memberships) in a cryptographically verifiable digital format |
| **Shadow Parliament** | LiquidVote's feature that automatically federates real government legislation for citizen deliberation and voting |
| **Liveness bit** | An identity attribute attesting that the holder is alive, preventing deceased identities from participating |
| **Insipid KYC** | A lightweight, low-friction identity verification tier (email/phone level) |
| **FOAM** | A decentralized, crypto-backed location service for geofencing |

</div>

<div style="break-before: page;"></div>

## Appendix B — Architectures Evaluated & Discarded

Over four years, the LiquidVote community evaluated and rejected the following technologies with documented rationale:

<div class="appendix-table">

| Technology | Year | Reason Rejected |
|---|---|---|
| Aragon Client | 2022 | Too complex for broad participation; DAO Court not maintained |
| Snapshot | 2022 | Not user-friendly enough for mass public use |
| Radix DLT | 2022 | Scrypto prevents loose coupling; ideology concerns |
| AERGO | 2023 | DPoS consensus creates oligarchy risk; centralized hints |
| CovenantSQL | 2023 | DPoS; susceptible to oligarchical influence |
| IBM Blockchain DB | 2023 | Required modifying 4,000 lines of PostgreSQL core |
| Credereum | 2023 | Centralized; covert channel risk in Merkle proofs |
| BigchainDB | 2022 | Key-value only; can't support relational schema |
| Decidim | 2022 | Ruby on Rails — cumbersome and high maintenance |
| ChainifyDB | 2023 | Professor Dittrich (Stuttgart) rejected licensing request |
| MangrovesDB | 2023–2025 | Partner went dark; unreachable since Aug 2025 |
| Worldcoin | 2022 | MPC iris scanning; Verus ZKP superior for user control |
| Proof of Humanity | 2022 | Centralized video verification; masks identity insufficiently |
| EOS Eden (fractal democracy) | 2023 | EOS ecosystem; offered collaboration but team committed to Verus |
| Loomio | 2023 | Discussion/voting tool; lacks delegation and blockchain integrity |
| CitizenOS | 2022 | Deliberation tool; inferior to LiquidFeedback for structured governance |
| Citizens.is (Robert Bjarnason) | 2022 | Debate format evaluated as polarizing rather than consensus-building |
| wethepeople.ca | 2022 | Interesting chord-diagram UX for consensus; no blockchain layer |
| ClearPoll / Poken / Vevox | 2022 | Polling tools only; no delegation, deliberation, or identity |
| Agora.vote | 2023 | Catalogued; not sufficiently differentiated |
| internetofvoters.com | 2024 | Predecessor project; abandoned blockchain due to scalability — the very problem PBaaS solves |
| Toto (usetoto.com) | 2025 | Noted as potential competitor by Blain Cellars |
| Votari.app | 2026 | Blockchain voting platform; flagged by the community as a competitor to monitor |

</div>

<div style="break-before: page;"></div>

## Appendix C — Academic References

<div class="appendix-compact">

This white paper and the LiquidVote architecture are informed by the following academic research:

1. Blum, C. & Zuber, C.I. — *"Liquid Democracy: Potentials, Problems, and Perspectives"* — Core theory of liquid democracy
2. Brill, M. et al. — *"Liquid Democracy with Ranked Delegations"* — Fractional and ranked delegation models
3. Schulze, M. — *"A New Monotonic, Clone-Independent, Single-Winner Election Method"* — The Schulze beatpath algorithm
4. Adler, A. — *"Liquid Democracy in Deutschland"* (2018) — Analysis of German implementations
5. Nathan, S. et al. — *"Blockchain Meets Database: Design and Implementation of a Blockchain Relational Database"* (IBM, PVLDB 2019)
6. Schuhknecht, F. et al. — *"ChainifyDB: How to Get Rid of Your Trusted Third Party"* (2019) — WLC consensus
7. El-Hindi, M. et al. — *"BlockchainDB: A Shared Database on Blockchains"* (PVLDB 2019)
8. Sharma, A. et al. — *"Blurring the Lines between Blockchains and Database Systems: the Case of Hyperledger Fabric++"* (SIGMOD 2019)
9. Ford, B. — *"Identity and Personhood in Digital Democracy: Evaluating Inclusion, Equality, Security, and Privacy in Pseudonym Parties and Other Proofs of Personhood"* (EPFL)
10. Benkler, Y. & Nissenbaum, H. — *"Commons-Based Peer Production and Virtue"*
11. Kemper, K. — *"CanaDAO: How We Return Power to The People"* (2022) — Founding booklet
12. Toutonghi, M.J., Toutonghi, M.F. & English, A.R. — *"Verus Vision Paper"* (2018) — PBaaS autochains, Proof of Virtue, and the foundational architecture for scalable blockchain voting
13. Theyse, M. — *"Scalability, Decentralization & Security — What Trilemma?"* (Verus Coin, Medium, Feb 2024) — Analysis of how PBaaS solves the blockchain trilemma

</div>

<div style="break-before: page;"></div>

## Appendix D — About the Team

LiquidVote is built by a volunteer community of Canadians passionate about governance reform:

| Name | Role | Background |
|---|---|---|
| **Kyle Kemper** | Founder & Visionary | Author of *CanaDAO: How We Return Power to The People*; former Executive Director, Blockchain Association of Canada |
| **Myles Dear** | Technical Lead & Architect | 28+ years in software engineering (Cisco, Ericsson); Python, C/C++, blockchain |
| **Blain Cellars** | Political Liaison | Chair of Calgary political associations; LiquidFeedback hosting; real-world deployment contacts |
| **Monkins (Chris)** | Verus Technical Advisor | Deep expertise in Verus blockchain, PBaaS, and VerusID |

We welcome new contributors from all backgrounds, skill sets, and political perspectives. The strength of LiquidVote is that it serves all voices equally.

---

<div class="keep-together">

<p align="center">
  <br/>
  <strong>LiquidVote</strong><br/>
  <em>Build the model. Make the old one obsolete.</em><br/><br/>
  <a href="https://liquidvote.ca">liquidvote.ca</a> · 
  <a href="https://github.com/mdear/liquidvote">GitHub</a> · 
  <a href="https://discord.gg/liquidvote">Discord</a>
  <br/><br/>
  <em>Copyright © 2026 LiquidVote Contributors · No rights reserved · Creative Commons Zero (CC0)</em>
</p>

</div>

<div style="break-before: page;"></div>

<div class="keep-together">

## Version History

<table class="version-table">
<tr><th>Version</th><th>Date</th><th>Author</th><th>Summary of Changes</th></tr>
<tr><td>1.7</td><td>2026-03-24</td><td>Myles Dear</td><td>Removed a community member's name from §20 Known Gaps, replacing with anonymous attribution. Removed remaining proto-document cross-references from whitepaper body and version history.</td></tr>
<tr><td>1.6</td><td>2026-03-24</td><td>Myles Dear</td><td>Expanded §15 Security & Resilience from threat table to full section: added §15.1 Attack Surface Philosophy (native atomic operations vs wrapping; Smart Transactions rationale), §15.2 Threat Model (expanded table with bridge/AMM exploit and MEV/front-running threats), §15.3 Trust Boundaries (three trust channels from L1 root).</td></tr>
<tr><td>1.5</td><td>2026-03-23</td><td>Myles Dear</td><td>Converted all 7 ASCII art diagrams to Mermaid (§8 Four Phases, §9 Delegation and Reward Decay, §11 Shadow Parliament, §12 Learning Tree, §14 Five Layers and Fractal Blockchains). Added Table of Figures after Table of Contents. Corrected roadmap checkboxes for incomplete items. Removed all internal cross-references to companion documents; whitepaper now stands alone.</td></tr>
<tr><td>1.4</td><td>2026-03-20</td><td>Myles Dear</td><td>Complete Prince PDF typesetting overhaul: removed global h1/h2 page-break rules; added explicit page-break divs and keep-together wrappers per PRINCE_FORMATTING_RULES.md. Fixed title page (removed broken emoji glyph). Converted Design Principles, Security, and Version History tables to compact HTML for single-page fit. Added Verus Falcon-512 quantum-safe distinction to No Backdoors section. Escaped all dollar signs to prevent KaTeX math interpretation. Replaced all emoji with text-safe alternatives. Fixed TOC heading stranded on its own page. Added keep-together wrappers for orphaned paragraph tails. Allowed appendix tables to break across pages.</td></tr>
<tr><td>1.3</td><td>2026-03-19</td><td>Myles Dear</td><td>Expanded §7 Self-Sovereign Identity with detailed identity acquisition process, VerusID three-authority model (primary/revocation/recovery), and Verus Vault time-lock. Added §12a subsections for low/no-tech identity acquisition and key recovery. All VerusID claims verified against official Verus documentation and "How Verus Tames the Wild Private Key" (Crypto Letters, 2020).</td></tr>
<tr><td>1.2</td><td>2026-03-19</td><td>Myles Dear</td><td>Typesetting improvements: added Prince PDF page-break CSS; replaced question-mark headings with declarative titles; added §7 Key Recovery subsection addressing credential loss and VerusID recovery.</td></tr>
<tr><td>1.1</td><td>2026-03-19</td><td>Myles Dear</td><td>Removed a team member from the document at their request.</td></tr>
<tr><td>1.0</td><td>2026-03-16</td><td>Myles Dear</td><td>Initial whitepaper: compiled from 16+ working sessions. Covers vision, identity, deliberation, delegation, voting, shadow parliament, civic education, architecture, security, phased delivery, 6-stream funding model, legal framework, governance, and known gaps.</td></tr>
</table>

</div>
