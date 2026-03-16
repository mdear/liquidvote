# LiquidVote Project History

> **Document Purpose:** Capture the complete chronological evolution of the CanaDAO/LiquidVote project from inception (March 2022) through the latest Discord activity (March 2026). This history provides context for how the mission, requirements, and architecture evolved over ~4 years of community deliberation.
>
> **Source Material:** 120 JSON channel exports, 50 PDF meeting minutes, 3,301 extracted messages from the CanaDAO🇨🇦 Discord server.

---

## Table of Contents

1. [Project Genesis](#1-project-genesis-march-2022)
2. [Phase 1: Ideation & Mission Formation](#2-phase-1-ideation--mission-formation-may-june-2022)
3. [Phase 2: Research & Scoping](#3-phase-2-research--scoping-july-august-2022)
4. [Phase 3: Tool Evaluation & Testing](#4-phase-3-tool-evaluation--testing-september-december-2022)
5. [Phase 4: Verus Discovery & Deep Technical Research](#5-phase-4-verus-discovery--deep-technical-research-january-april-2023)
6. [Phase 5: Conceptualization & Feature Design](#6-phase-5-conceptualization--feature-design-may-december-2023)
7. [Phase 6: LiquidVote Pivot & Identity Focus](#7-phase-6-liquidvote-pivot--identity-focus-october-2023-august-2024)
8. [Phase 7: Consolidation & AI-Assisted Development](#8-phase-7-consolidation--ai-assisted-development-september-2024-march-2026)
9. [Mission Statement Evolution](#9-mission-statement-evolution)
10. [Architectures Examined and Discarded](#10-architectures-examined-and-discarded)
11. [Architectures Ultimately Chosen](#11-architectures-ultimately-chosen)
12. [Key People and Roles](#12-key-people-and-roles)
13. [Academic Research & External Contacts](#13-academic-research--external-contacts)

---

## 1. Project Genesis (March 2022)

**Date:** 2022-03-09
**Source:** #👉︱start-here, #🔗︱official-links

CanaDAO was founded by **Kyle Kemper** ("Kemper | Degent General"), who is the half-brother of Canadian Prime Minister Justin Trudeau and a self-described political opposite. Kyle is the former Executive Director of the Blockchain Association of Canada.

The Discord server was created on March 9, 2022, with the founding mission:

> *"Mission: Provide a next-generation democratic operating system for Canada"*
> — #👉︱start-here, 2022-03-09

The companion Twitter account declared:
> *"Purpose: To Restore Power to the People / Vision: Enable Liquid Democracy / Mission: Build a Civic DAO"*
> — #🔗︱official-links, 2022-03-09

Kyle Kemper published **"CanaDAO Booklet #1: The Stage is Set"** as the founding manifesto. Key problems identified in the booklet:
- Tyranny of the majority in first-past-the-post voting
- Disproportionate representation (e.g., PPC got 5% popular vote but 0 seats)
- Party whipping overrides individual conscience
- Media capture (25% of journalist salaries paid by federal government)
- Centralization of power designed to maintain hierarchical status quo

The booklet was motivated in part by the aftermath of the **Freedom Convoy** and broader concerns about government overreach during COVID-19 pandemic responses.

---

## 2. Phase 1: Ideation & Mission Formation (May–June 2022)

**Sessions:** Working Sessions 1–6
**Source:** Session PDFs, #📩︱whitepaper, #Problem

### Working Session 1 (May 27, 2022)
**Attendees:** Myles (mdear/LukaBloomRox), Corey (Cdogg), Ryan (RyanCoordinator), Landphil, Calisto

The founding team established the project's Mission/Vision/Values framework:
- **Mission:** Provide a next-generation democratic operating system for Canada
- **Vision:** Build and deploy a politically-agnostic, legitimate, secure voting and governance platform
- **Values:** Transparent operations, individual privacy, self-sovereignty, FOSS, censorship resistance, independence from Canadian law

The concept of a **"dual-power structure"** was introduced — CanaDAO would operate alongside existing government rather than replacing it.

### Working Session 2 (June 3, 2022)
The team defined initial specification requirements:
- Reputation and accountability systems
- 1 human, 1 vote with selective liquid delegation and revoking
- Decentralized, FOSS, scalable, private, permissionless, censorship-resistant

A **roadmap** was drafted:
1. Public position paper (Open Letter)
2. Draft spec characteristics
3. Draft software spec
4. Fundraising for buildout

**Critical decision:** Focus on documentation and community before product building.

### Problem Statement Articulation (June 2022)
The #Problem channel captured the core grievance:

> *"One problem: representatives accountability is modeled on multi-year timelines, when technology exists to do delegation on the order of days and hours."*
> — RyanCoordinator, #Problem, 2022-06-03

> *"The 'Email your MP' is a highly ineffective mechanism for holding leaders accountable."*
> — Cdogg, #Problem, 2022-06-08

### Working Session 4 (June 17, 2022)
**Critical architectural decision:** The team proposed splitting into **two organizations**:
1. A DAO to build the generic, morally-neutral infrastructure
2. CanaDAO as the Canadian instantiation/plugin

> *"Core DAO with Canada plugin = CanaDAO — decision making on software keeping in mind other countries adopting"*
> — Cdogg, #📩︱whitepaper, 2022-06-03

### The Sedition Scare (Sessions 5–6, June–July 2022)
Gregory Arago raised a critical warning: framing CanaDAO as "reinventing democracy" risked being perceived as **sedition** against the Canadian government. This caused a significant reframing:

> *"Building an ecosystem over the next 100 years that provides more value than the current system is not sedition."*
> — Session 6 consensus, 2022-07-01

The team adopted a **100-year horizon** and rejected confrontational language in favor of parallel system building. This concern would resurface repeatedly through 2024.

---

## 3. Phase 2: Research & Scoping (July–August 2022)

**Sessions:** Working Sessions 7–14
**Source:** Session PDFs, #🧐︱research, #🧠︱learn, #Liquid Democracy

### LiquidFeedback Discovery (July 2022)
On July 19, 2022, LukaBloomRox discovered **LiquidFeedback** — the open-source liquid democracy software from Germany built by Interaktive Demokratie e.V. This became a turning point:

> *"[LiquidFeedback] has appendices that show all the algorithms they use to sort issues up for debate, as well as suggestions within these issues, to ensure minorities get a voice but noisy minorities are filtered."*
> — Gramma'J, #Liquid Democracy, 2022-11-08

The team studied the LiquidFeedback white paper extensively, noting its Schulze beatpath ranked-choice voting, phased deliberation model, and PostgreSQL backend.

### WCAG 3.0 as a Model for Section Maturity (July 2022)
LukaBloomRox referenced the **W3C Accessibility Guidelines (WCAG) 3.0 Working Draft** as a model for how the project itself should track the maturity of its own sections — breaking deliverables into independently-tracked sections with their own status and progress. This early reference also planted the seed for WCAG compliance as a non-negotiable requirement for the platform.
> — LukaBloomRox, #governance, 2022-07-20

### 3-Tier Architecture Proposal (Session 9, July 22, 2022)
The team proposed a **3-tier architecture**:
- **Base tier:** Universal/nation-agnostic
- **Country tier:** Canada-specific
- **Regional/sub-tier:** Provincial/municipal

### Identity Research Begins (August 2022)
LukaBloomRox met with **Huang Lin** (former CTO of Suterusu) to discuss privacy-preserving identity. This triggered a massive research effort into **Identity-Based Encryption (IBE)** and **Anonymous Hierarchical Identity-Based Encryption (AHIBE)**, producing a bibliography of 26+ academic papers.

On August 22, 2022, Cdogg discovered **NotebookLabs** — a Y Combinator-backed project offering ZK-proof-based identity verification.

### Session 11 Roadmap (August 5, 2022)
The team produced a multi-year roadmap:
- **2022:** Documentation, 2,500 Twitter followers, governance forum, 5-10 core team, first grant, multi-sig wallet
- **2023:** Architecture for decentralized deliberation & voting OS, fund 5-10 DAOs, Research Program
- **2024:** 1 Canadian municipality using DAO tooling

### Mission Refinement (Session 12, August 12, 2022)
The mission was expanded to explicitly include three pillars:

> *"Build a next-generation decentralized democratic web3 operating system for Canada, including deliberation, polling and liquid democracy applications"*
> — Session 12 Minutes

### Session 13 Pivot (August 19, 2022)
Two significant decisions:
1. **"web3" removed from the mission statement** — it alienated Bitcoin maximalists and sounded like a buzzword
2. **Deliberation identified as the first product** — dubbed "NEW PARLIAMENT"

Agile methodology was formally adopted over Waterfall.

### Electoral Reform Landscape (May–December 2022)
A persistent thread throughout Phase 2 was the broader Canadian electoral reform movement and CanaDAO's relationship to it. Multiple members tracked Fair Vote Canada's campaigns for proportional representation, but **Blain Cellars articulated the core frustration** (#🌐︱other-orgs, 2022-12-07):

> *"It seems to me that moving from FPTP to PR is, at best, like going from horse and buggy to a Model-T. The Fair Vote Canada discussion group is amazingly active, but they ignore the tail wagging the dog problem, and they have been completely uninterested in my suggestions that some form of liquid democracy would be FAR superior."*

Key events tracked by the team:
- **London, Ontario ranked ballot saga:** The city adopted ranked-choice voting in 2018, only to have it **removed by the Ford government** via Bill in October 2020. Gramma'J documented this with a quote from Dave Meslin (#🌐︱other-orgs, 2022-10-13). Cambridge and Kingston were also exploring ranked-choice ballots.
- **Alaska ranked-choice voting under attack** — Gramma'J tracked efforts to repeal Alaska's open nonpartisan primary and ranked-choice general election (#🌐︱other-orgs, 2022-08-29).
- **Charter Challenge for Fair Voting:** LukaBloomRox flagged a constitutional challenge (charterchallenge.ca) with a **court date of September 2023**, arguing that Canada's first-past-the-post system violates the Charter of Rights (#💼︱legal-and-tax, 2023-05-18).
- **Ontario Citizens' Assembly on Electoral Reform:** RyanCoordinator shared the official government document from citizensassembly.gov.on.ca (#💬︱general-chat, 2022-08-04).
- **Elon Musk on direct democracy:** LukaBloomRox noted Musk's public statement that it should be harder to create laws than to remove them, resonating with the project's "100-year horizon" approach (#💬︱general-chat, 2022-05-14).

The team's conclusion: electoral reform movements like Fair Vote Canada were allies but aimed too low — replacing one static system with another. Liquid democracy was the **generational leap** beyond proportional representation.

### Indigenous Governance Inspiration (December 2022)
LukaBloomRox referenced a paper on **pre-existing Native American indigenous systems of governance and their effect on the American constitution** (liquid-democracy-journal, Issue 7, 2022-12-31). This research documented how concepts of consensual governance, federated councils, and delegation of authority in Haudenosaunee (Iroquois Confederacy) governance structures had directly influenced the American Founders — providing historical precedent for the kind of distributed, delegative governance CanaDAO was building.

### Citizen Assembly & Sortition Research (June–December 2022)
The team surveyed real-world citizen assembly experiments to validate the deliberation model:

- **German-speaking Belgian Citizens' Council:** A permanent, institutionalized citizen assembly model studied via Carnegie Europe (#⚖︱governance, 2022-06-20).
- **WeGovNow:** A three-year EU-funded trial across three European cities with **10,000+ participants** using LiquidFeedback — one of the largest liquid democracy deployments ever (#⚖︱governance, 2022-12-31).
- **Yorkshire Citizen Consultation:** Used LiquidFeedback for regional policy input (#⚖︱governance, 2023-01-03).
- **LiquidFriesland:** A German county's liquid democracy experiment, studied for lessons on adoption and attrition (#🧐︱research, 2022-12-26).
- **National Citizens' Inquiry (Canada):** Preston Manning announced a national citizens' inquiry, tracked by Gramma'J (#🌐︱other-orgs, 2022-11-03), with follow-up "way forward" discussions in late 2023.
- **Lawrence Lessig's deliberations.us:** Recommended by Joshua Tan (Metagov) as a reference deliberation platform (#🌐︱other-orgs, 2023-01-08).

### Direct vs. Representative Democracy Philosophy (March–May 2022)
The earliest Discord threads grappled with the fundamental tension between direct and representative democracy. **tw** posted an extensive vision (2022-03-24) for a synergistic system where MPs would keep default votes but citizens could override via liquid democracy, with thresholds above 50% for charter changes and forced liquid democracy for highly technical domains.

**LukaBloomRox** framed the spectrum clearly (#💬︱general-chat, 2022-03-25):
> *"Delegation of vote and referendum are on two sides of the spectrum while liquid democracy allows for shades of grey in between."*

**Cdogg** and **landphil** advocated for tool-agnosticism (#💬︱general-chat, 2022-03-23):
> *"Focus on building a toolset that can change the world, rather than focus on a specific agenda. CanaDAO is more about building a better infrastructure."*

LukaBloomRox also studied the **California ballot initiative system** as a cautionary tale — a Vox article documenting how poorly executed direct democracy created more problems than it solved (#⚖︱governance, 2022-06-20). This cemented the project's commitment to **prerequisite-based participation** (later formalized as the e-learning qualification system in Phase 5).

### Distributed Storage Evaluation — IPFS vs. Arweave vs. Jackal (May 2022–January 2023)
A spirited debate about off-chain content storage ran across several months:

**RyanCoordinator** was the strongest IPFS advocate (#🌐︱other-orgs, 2022-05-20):
> *"IPFS and Protocol Labs are 100% legit and built to last."*

He was skeptical of Arweave's "pay once, store forever" model (#🌐︱other-orgs, 2022-06-06):
> *"'Pay once, receive services without cost forever thereafter' just seems fundamentally unsustainable."*

**LukaBloomRox** analyzed Arweave's storage endowment economic model in detail — a 200-year archival guarantee funded by declining storage costs, but with possible Ponzi-scheme concerns (#🌐︱other-orgs, 2022-06-08).

**Gramma'J** introduced **Jackal Protocol** (Cosmos ecosystem) as a "decentralized Dropbox" with instant retrieval, unlike Arweave's archival focus (#🌐︱other-orgs, 2022-10-10). The distinction was clarified: Arweave was archival (not instantly retrievable), while Jackal was live-access. **Sia SkyNet** was also compared for short-term decentralized storage.

**Monkins** noted a critical IPFS limitation — files are **garbage collected if not pinned** — and suggested Filecoin as the incentivized pinning layer (#🌐︱other-orgs, 2023-01-24). Monkins personally preferred Arweave and stored VerusID bio data on it.

**deeehm** proposed the architectural principle that became foundational (#🌐︱other-orgs, 2023-02-11):
> *"If we were to run the database on IPFS then I imagine we'd have and promote nodes and pin the data. This would not be for voting results IMO, that would be kept on chain."*

This crystallized the **on-chain vs. off-chain boundary**: voting results on-chain (Verus), deliberation content and course material off-chain (IPFS/Arweave). Additional storage contenders evaluated later included **Joystream** (13 storage nodes, 7 distribution nodes across 4 continents, ~55 TB, ~5-7M requests/month) and Verus's own fractal-chain CDN capabilities.

### BC Self-Sovereign Identity Pilots (August 2022–February 2024)
British Columbia's pioneering SSI work was tracked closely:

- **Gramma'J** reported (#🌐︱other-orgs, 2022-08-26): *"British Columbia has been at the forefront with Self-Sovereign Identity… Manning published a book, Self-Sovereign Identity… contains a chapter titled 'Canada: Enabling Self-Sovereign Identity' — Chapter 23."*
- **Sovrin** was identified as the organization powering BC's SSI provider (#🌐︱other-orgs, 2022-08-28).
- Alberta and BC both offered **CRA sign-in via Digital ID** (#🌐︱other-orgs, 2022-08-29).
- **DIACC Proof of Concept report:** LukaBloomRox reviewed BC Government's verifiable credential issuer kit POC via diacc.ca and bc-digital-trust (#🍁︱british-colombia, 2024-02-06).
- **BC Wallet open source comparison:** LukaBloomRox requested a formal comparison between BC Wallet's open-source codebase and Verus.io's identity system (#🍁︱british-colombia, 2024-02-07).
- **Federal government credential issuers:** LukaBloomRox identified and contacted Aviary Technologies (Brian Richter agreed to meet), Bluink, Credivera, and TrustScience as potential partners for verifiable credential integration (#🌐︱other-orgs, 2023-10-09).
- **Ottawa municipal outreach:** LukaBloomRox asked the City of Ottawa to provide digitally verifiable voting credentials; they pointed to the province. He also found the federal **User-Centric Verifiable Digital Credentials** initiative on GitHub (canada-ca/ucvdcc) (#💬︱general-chat, 2024-02-07).

---

## 4. Phase 3: Tool Evaluation & Testing (September–December 2022)

**Sessions:** Working Sessions 15–30
**Source:** Session PDFs/channels, #Snapshot, #Vocdoni, #Aragon

### Session 15: Wallet Security Comparison
Gramma'J produced a comprehensive **Wallet Security Comparison** spreadsheet evaluating SSI wallet solutions (BC Wallet, Jolocom, Lissi, esatus, Spherity) comparing key storage, authentication, and recovery mechanisms.

### DID Requirements Specification (October 22, 2022)
LukaBloomRox published the most detailed requirements specification in the project's history (#🧐︱research, 2022-10-22):

- On-chain using distributed ledger technology
- Anonymous (cannot determine signer's identity)
- No back doors or master/skeleton keys
- No key recovery (prevents attack vector)
- Quantum resistant (lattice-based crypto)
- Censorship resistant
- Support for badges/metadata (reputation, certifications)
- Forward/backward security of non-exposed decryption keys
- Deployable on limited mobile devices (iPhone, Android) with reliance on decentralized computing for heavier operations
- **Support for users without mobile devices:** Local community support points (faith-based groups, senior's support organizations, veteran's clubs, local libraries) must be able to facilitate participation for non-tech users
- Multiple public identities from one private identity
- Alive/dead badge (multisig for death attestation)

### Aragon Client Testing (Session 21, October 14, 2022)
The first "demo day" deployed a test DAO to Mumbai Polygon testnet. Results were mixed — functional but complex and hard to understand.

**Key insight:** CanaDAO's best role could be **"proving viability of a product stack"** rather than building from scratch.

### Snapshot Testing (Sessions 22–25, October–November 2022)
Snapshot was tested on Görli testnet. Delegation eventually worked, but the critical verdict:

> *"Snapshot is not currently user-friendly enough for mass public use."*
> — Session 25 Minutes, November 11, 2022

### Vocdoni Evaluation (Session 26, November 18, 2022)
Vocdoni was tested and validated as **user-friendly** with email-based whitelisting. It had been used in real elections (FC Barcelona, Bellpuig municipal referendum, Omnium cultural association). Confirmed as **ID-agnostic**.

**Evaluation outcome:** Vocdoni was **not selected** for the final stack. While its UX was strong, maintaining two separate voting/deliberation systems (Vocdoni + LiquidFeedback) introduced unnecessary integration complexity. LiquidFeedback's polling mode covers lightweight use cases, and the later three-tier voting architecture handles cost scaling through shared/dedicated/ephemeral chains rather than a separate polling tool. Vocdoni remains a useful UX benchmark.

### Represent.me Demo (Session 28, December 2, 2022)
**Ed Dowding**, creator of Represent.me, gave a live demo showcasing:
- 1 person, 1 vote with topic-based delegation
- "Radioactive decay" — voting power decreases if inactive
- "Blending" — aggregate group votes as advisory
- Development cost benchmark: ~**£80,000 GBP**

### Broader Platform Landscape Survey (2022)
Beyond the tools the team tested hands-on, a wide survey of existing platforms was conducted:

- **ClearPoll, Poken Company, Vevox, PollEverywhere, Slido, Typeform:** gregoryarago catalogued polling alternatives, none of which had delegation or deliberation features (#💬︱general-chat, 2022-04-06).
- **CitizenOS:** Recommended by goodtech (2022-12-17), evaluated by LukaBloomRox as a deliberation tool but found inferior to LiquidFeedback for the project's needs.
- **Citizens.is (Robert Bjarnason):** Blain Cellars evaluated its debate format but found it polarizing rather than consensus-building (#💬︱general-chat, 2022-12-17).
- **wethepeople.ca:** Blain Cellars flagged its perspective/interest-based approach with chord diagrams for consensus visualization — an interesting UX reference (#💬︱general-chat, 2022-12-19).
- **Agora.vote:** Catalogued by LukaBloomRox as another voting platform (#🌐︱other-orgs, 2023-01-05).
- **Represent.us:** Cdogg tracked this US anti-corruption organization that focused on getting bills passed through traditional legislative processes (#🌐︱other-orgs, 2022-07-23).
- **Adhocracy+ / liqd.net:** Identified as a sister project to LiquidFeedback, built by the same Association for Interactive Democracy (#🌐︱other-orgs, 2023-01-02).

### EOS Eden Fractal Democracy Outreach (January 2023)
**Dario** from EOSsupport.io reached out in the #🤝︱partnerships channel (2023-01-08), describing **four communities** already using EOS-based "political playoffs or consensus playoffs" — a fractal democracy voting system. He offered to customize the tooling for CanaDAO and proposed a meeting. While the team ultimately chose Verus over EOS, this validated that on-chain delegative voting was being attempted in other ecosystems.

### German Pirate Party Cautionary Tale (January 2023)
LukaBloomRox studied the **German Pirate Party's** experience with LiquidFeedback — the most prominent real-world liquid democracy deployment — and identified a critical failure mode: **delegation concentration**. He referenced **Anya Adler's PhD thesis** documenting how top delegates accumulated disproportionate power, undermining the egalitarian intent (#💬︱general-chat, 2023-01-10). This research directly influenced the project's later designs for delegation caps, radioactive decay of unused delegation, and prerequisite-based qualification.

### LiquidFeedback Secret Ballot Breakthrough (December 28, 2022)
LukaBloomRox identified a critical insight (#🧐︱research, 2022-12-28):

> *"I finally found why LiquidFeedback claims it can never operate at a countrywide level outside the internal decisionmaking within political parties: the lack of secret ballots. However, with our decentralized identity solution... somebody could present an authorized identity in a way that they still remain completely anonymous, so this assumption is no longer true."*

This was the key intellectual breakthrough that made the project's core architecture viable: **ZK-proof identity could overcome LiquidFeedback's fundamental limitation** of open-only ballots.

### Architecture Direction (Session 30, December 16, 2022)
The team defined a **nested silo/container architecture**: region → city → province → national → global. And made a pivot:

> *"Not the best use of our time to focus on DID, focus on the liquid democracy platform side"*
> — Session 30 Minutes

---

## 5. Phase 4: Verus Discovery & Deep Technical Research (January–April 2023)

**Sessions:** Working Sessions 33–42
**Source:** Session channels, #Verus, #Database on the Blockchain, #DID

### Verus Blockchain Introduction (Session 33, January 14, 2023)
**Monkins** (Chris), a Verus community developer, joined and gave a **two-hour deep dive** into the Verus blockchain. Key discoveries:

- **L1 identities at consensus level** — not smart contract based
- **Hierarchical identity system:** `CanaDAO@` → `voter.CanaDAO@` sub-IDs
- **PBaaS (Public Blockchains as a Service):** Each voting instance on its own chain
- **50% PoW / 50% PoS** hybrid consensus ("Proof of Power")
- **No traditional smart contracts** — all primitives (tokens, voting, ZK transactions, LPs) built into L1
- **Decentralized bridge** to Ethereum
- **Fair launch:** No premine, no VCs, no dev rewards
- **Quantum resistance** via Falcon-512

### Markus Brill Correspondence (January 9, 2023)
LukaBloomRox received a detailed response from **Professor Markus Brill** (University of Warwick), a leading liquid democracy researcher. Brill provided analysis of fractional/ranked delegation models and pointed to **Electric.vote** as an implementation reference.

### Database-on-Blockchain Research (January–February 2023)
The team studied five academic papers in depth:

1. **IBM "Blockchain Meets Database"** — required ~4,000 lines of PostgreSQL modifications (dealbreaker)
2. **ChainifyDB** — WLC consensus layered on top of unmodified DBMS (preferred approach). Up to 6x higher throughput than Hyperledger Fabric
3. **Credereum** — centralized, covert channel risk in Merkle proofs (rejected)
4. **BlockchainDB** — key-value only, too restrictive for relational needs
5. **Fabric++** — showed blockchain bottlenecked by crypto, not DB

### AERGO Evaluation (January 23–25, 2023)
AERGO was evaluated because it uses **Lua** (same language as LiquidFeedback) and has SQL-like smart contracts. However, it was **rejected** because:
- DPoS consensus creates susceptibility to oligarchical influence
- Whitepaper hints at restricted access/centralized control
- LukaBloomRox: "anathema to our stated values"

### Verus Identity vs Radix Personas Debate (January 2023)
A vigorous debate occurred between Monkins (Verus advocate) and Peter Kim (Radix developer) in #DID. Monkins produced a feature comparison showing Verus ID capabilities including revocation, recovery, vaulting, ZK endpoints, and nested identities — all at L1 consensus level.

### Geolocation Requirements (Session 36, February 2023)
**FOAM** (decentralized crypto-backed location services) was identified as critical for geofencing voting initiatives to jurisdictions.

### Identity Liveness Requirement (Session 36)
The team defined that identity must have a **"liveness bit"** — only a live person can vote; only an approved coroner's office can flip the bit to "dead."

### Mike Toutonghi Meeting — PBaaS Voting Architecture (April 22, 2023)

A pivotal meeting occurred when LukaBloomRox met with **Mike Toutonghi** (Verus lead developer and co-author of the Verus Vision Paper) and Oink on the Verus Discord biweekly call. Toutonghi directly confirmed that Verus PBaaS 1.0 was live and outlined a specific architecture for blockchain-backed voting:

**Key technical insights from Toutonghi:**
- **Ephemeral voting chains:** Launch a dedicated PBaaS chain for each voting period; archive all data and a 32-byte proof point; then abandon the chain entirely
- **Voter-secured elections:** Voters stake on the voting chain, personally securing the election they participate in — "the voters protect the chain through their staking power"
- **Notarization as proof:** A single notarization can prove anything on the blockchain behind it; the 32-byte proof point can be replicated infinitely — data without a proof point is worthless, but with it, every copy is provable
- **Independent bandwidth:** Each voting chain operates with its own bandwidth — "each chain is independent bandwidth, doesn't congest anything else"
- **Database archival model:** Use PostgreSQL to archive chain data for queries and analysis; the chain itself can be abandoned while the database + proof point = permanently provable record
- **Cost model:** 10,000 VRSC to launch a PBaaS chain (5,000 to parent chain miners, 5,000 to new chain miners)
- **Flexible implementation:** "Mike has in mind numerous different ways to implement voting with existing Verus features and tools"

LukaBloomRox synthesized the critical architectural question that would shape subsequent design:

> *"Ultimately we need to figure out what information belongs on the native CanaDAO (or fractal derivative) blockchain, what information belongs on a DB overlay also on-chain, and which information belongs off-chain. We need to figure out what chains need to be launched and when chains need to be retired."*

This meeting also introduced **Jorian** from the Verus community, who had built a [Rust RPC wrapper for Verus](https://github.com/jorian/rust-vrsc-rpc) — a potential building block for LiquidVote's backend integration.

> Source: #Verus channel, April 22, 2023; referenced also in #⌨︱software-dev

### Badge-Based Identity Model (Session 36)
A trust model emerged paralleling web2 certificate authorities:
- Nursing badge contingent on valid professional registration
- Hockey club badge for showing up with gear (low-stakes)
- Government KYC via entities like valu.earth (high-stakes)

---

## 6. Phase 5: Conceptualization & Feature Design (May–December 2023)

**Source:** #📝︱working-session-notes, #💬︱general-chat

### Self-Funding Model (June 2023)
LukaBloomRox proposed a self-funding architecture:
- Mobile app with built-in Verus miner
- Half of mining rewards to user wallet
- Portion to DAO overhead
- Portion flows up delegation chain (incentivizing delegation)

**Later discovery (Phase 7):** The team learned that Verus's VerusHash 2.2 algorithm, while technically capable of running on a phone, saturates all CPU cores during mining — rendering the device effectively unusable for anything else. The Verus mining community overwhelmingly uses **dedicated idle devices** (old phones with batteries and screens removed, mounted on powered rigs like CellHasher) rather than everyday smartphones. This means the "mine while you vote" vision requires revision: mining would realistically occur on dedicated spare devices or during overnight charging, not simultaneously with normal app use.

### E-Learning & Gamified Qualification System (June–September 2023)

One of LiquidVote's most distinctive design concepts emerged across working-session-notes, #⬜︱macro-ideas, and #british-colombia between June and September 2023. The vision integrated civics education directly into the governance platform through a multi-layered system:

#### Initiative Prerequisites
Initiatives put to a vote would declare **prerequisite courses** that voters must have passed before being eligible to participate. Delegation would require no qualifications, but voting on complex national governance issues would require demonstrated understanding. LukaBloomRox described this as a "learning tree" of interdependent courses:

> *"Voting on complex issues in national governance requires prerequisites to be met. We would create a 'learning tree' which is a series of interdependent courses that, if passed by the user, would cause badges to show up on their decentralized identity that would cause them to 'level up' and qualify to engage in more issues. They would see 'greyed out' issues on their feed that meet their stated preferences but they are 'one level removed' from qualifying for, thus giving the user a learning path to qualifying to engage on issues that they care about."*
> — LukaBloomRox, #📝︱working-session-notes, 2023-06-16

Passing a course would write a badge into the user's decentralized Verus identity, potentially with an **expiration date** requiring periodic refresher training.
> — LukaBloomRox, #british-colombia, 2023-09-04

#### AI Video Generation from Human-Authored Scripts
The content delivery mechanism was envisaged as **AI-generated videos rendered from human-written text scripts**. LukaBloomRox evaluated several AI video platforms:

- **Lumen5** (July 17, 2023): Could produce AI videos from text input, but lacked API access at the time (#⬜︱macro-ideas)
- **Synthesia** (July 28, 2023): Had unsupported Zapier API access, bespoke TTS engine, and the ability to embed emotional expression hints in scripts. Offered stock and custom avatars. Salesperson confirmed that general political education presenting multiple sides would be acceptable use. Rendering: ~7–10 minutes per 1 minute of video. (#⬜︱macro-ideas)
- **HeyGen**: Evaluated as a Synthesia alternative

The target pipeline: a teacher or course author would write or edit a text script (with embedded avatar behavioral cues such as winks or other subverbal expressions), commit it to a Git repository, and a CI/CD pipeline would automatically re-render the AI video and publish it:

> *"I foresee the possibility of creating a CI/CD pipeline where a single push to the git repo (ie. changing of wording of a course, changing of the avatar's behavior when delivering the course — ie, wink or other subverbal cue) would result in a new AI video being automatically rendered and published into our corpus."*
> — LukaBloomRox, #british-colombia, 2023-09-04

#### Courseware Under Version Control ("Courseware as Democratized Code")
Course content would be stored as **Markdown and Sphinx Restructured Text (RST)** in a Git repository, leveraging LiquidFeedback's "GitHub mode" (democratic revision control) to govern all changes. LukaBloomRox provided working examples of documentation-as-code from his own professional experience (Cisco pyATS docs) and from political science slideware at UNT:

> *"If the political courseware could be in a textual format with graphic collateral (ie. Markdown and Sphinx Restructured Text) then LiquidFeedback's GitHub mode would be most useful in democratizing access — no change would be made to the course unless those who already have badges indicating they passed the course and on what date vote on the change."*
> — LukaBloomRox, #📝︱working-session-notes, 2023-06-17

Sphinx's cross-linking facilities would allow content in one course to link to content in another, forming an interconnected knowledge graph.

#### Update Rights Governed by Course Graduates via LiquidFeedback
A critical governance design: **only users who had already passed a course** would have the right to deliberate and vote on changes to that course's content. Updates would follow the same LiquidFeedback initiative model used for governance — proposals to add, remove, or change course material would be submitted as suggestions (analogous to GitHub issues) or full change proposals (analogous to pull requests), and the community of course graduates would deliberate and vote:

> *"Once the course content is set, who maintains it? If I pass a course does this give me a vote on updating/changing content over time? ... What mechanisms are in place that the originators who want to keep content skewed MUST respond to requests for update/evaluate change requests and pull requests?"*
> — LukaBloomRox, #📝︱working-session-notes, 2023-06-17

The expectation was that courses might start biased but would self-align over time as more people from diverse perspectives complete them and gain update rights: *"all echo chambers would have a chance to contribute to the course content (left, center, right, white, black, red, ...) and any course could be challenged as being too biased one way or another."*

#### Crowd-Sourced via High School Civics Teachers
The initial corpus of course content was envisaged as being **crowd-sourced from high school teachers** across Canada, specifically those teaching political science and civics:

> *"I'm proposing to attract high school teachers from around the country who are interested in creating a corpus of political science videos that may be accepted by legislators as prerequisites that people wanting to vote on particular initiatives must pass."*
> — LukaBloomRox, #british-colombia, 2023-09-04

The broader question of who should author the genesis content was explored: elected representatives, members of the public, government-trusted domain advisors, high school political science teachers, university experts, experienced politicians, or existing governmental consultants. High school teachers were favored as the initial seeding strategy because they already had the pedagogical skills and subject matter grounding, without the political baggage of incumbent power structures.
> — LukaBloomRox, #📝︱working-session-notes, 2023-06-17

#### Accessibility of E-Learning Content
Accessibility was also considered: proper descriptive audio tracks for AI-generated videos, integration of sign language avatars (Signapse AI was referenced), and automatic rendering of scripts to cognitively simpler versions for citizens with intellectual disabilities (certified via a medical badge on their digital identity).
> — LukaBloomRox, #⬜︱macro-ideas, 2023-07-21

### Shadow Parliament Concept
Kyle Kemper's idea to automatically federate current governmental bills into LiquidFeedback for citizen deliberation was developed further — a "shadow parliament" where citizens debate actual legislation.

### Charity:Water Funding Model (Session 42, March 2023)
A key strategic principle was established: **CanaDAO must be rent-free for end users**, with admin/infrastructure costs funded through separate channels, modeled on charity:water's approach where 100% of public donations go to projects.

### Legal Framework Research — DAO Personhood & Code Deference (June–July 2023)
The #💼︱legal-and-tax channel became a hub for exploring how CanaDAO/LiquidVote could exist within legal systems:

- **Ooki DAO enforcement action:** LukaBloomRox tracked the CFTC's precedent-setting ruling that treated a DAO as a legal person — a cautionary example demonstrating that ignoring legal structure was not an option (#💼︱legal-and-tax, 2023-06-18).
- **LexDAO engagement:** Gramma'J discovered LexDAO — a *"cutting-edge, decentralized collective of forward-thinking lawyers"* (#🌐︱other-orgs, 2023-06-15). LukaBloomRox and Toronto lawyer **StinkyPinky (Andres Dovale)** explored pro bono legal support through LexDAO (#💼︱legal-and-tax, 2023-06-26).
- **"Code Deference" and Firm Protocol:** StinkyPinky introduced the key legal concept (#💼︱legal-and-tax, 2023-07-11):
  > *"Whatever happens on-chain is subsequently recognized by the bylaws as a valid corporate action, i.e. 'code deference'."*
  
  This referenced the **Firm Protocol** academic paper (SSRN), which proposed a legal architecture where a corporation's bylaws explicitly recognize blockchain-recorded actions as binding corporate decisions.
- **Wyoming DAO Acts:** LukaBloomRox analyzed Wyoming's pioneering DAO legislation but noted limitations (#⚖︱governance, 2023-06-19). Gramma'J tracked subsequent Wyoming DAO bill updates (#⚖︱governance, 2024-03-17).
- **Jacob Robinson podcast:** Gramma'J found a Canadian lawyer specifically focused on legal frameworks for blockchains and DAOs (#🌐︱other-orgs, 2023-01-05).
- **CanaDAO trademark registration:** Estimated at **$3,500 + $750 for logo** (#💼︱legal-and-tax, 2022-08-25).
- **LexDAO risk strategy:** A Crypto Valley Association research paper on DAO risk management was reviewed (#🌐︱other-orgs, 2023-11-30). Gramma'J shared a pivotal reframing from a LexDAO member: *"Focus as little as possible on cryptocurrency and more towards cryptography and how that can help improve existing systems"* (#💬︱general-chat, 2023-11-19).
- **Canadian tax expertise:** **cryptotaxlawyr** joined the Discord (2024-01-14), identifying as a Canadian tax lawyer with practice in traditional and Web3-focused tax planning, tax litigation, and corporate tax — a potential future advisor.

### Digital Identity Constitutional Concerns (August 2022–February 2024)
Running parallel to the SSI technical research was a thread of deep concern about **government overreach in digital identity**:

- **JCCF Workshop:** Gramma'J flagged the Justice Centre for Constitutional Freedoms' workshop on *"The growing threat of Digital ID technologies in Canada"* (#🌐︱other-orgs, 2022-08-14).
- **WHO Digital Passport:** Gramma'J tracked the WHO's digital passport/ID system tied to pandemic treaty negotiations (#🌐︱other-orgs, 2022-06-29).
- **Known Traveler Digital ID:** Gramma'J reported on a **$105 million Liberal government partnership with the World Economic Forum** for a Known Traveler Digital ID program (#💬︱general-chat, 2022-10-05).
- **Bill C-26 Backdoors:** Gramma'J highlighted a Globe and Mail article exposing that Ottawa was seeking power to create **secret backdoors in Canadian networks** (#🧐︱research, 2024-05-30). LukaBloomRox's response was unequivocal:
  > *"NO BACK DOORS FOR CANADAO. Period."*
  > — #🧐︱research, 2024-06-07
- **Pan-Canadian Trust Framework (PCTF):** LukaBloomRox critiqued it as *"very heavy on full disclosure, no zero knowledge proof"* — meaning it required revealing personal data rather than proving attributes without disclosure (#🧐︱research, 2023-10-10).
- **Tracing keys prohibition:** LukaBloomRox posted a strong warning: *"AVOID AT ALL COSTS any research that discusses 'tracing keys'"* — referencing Snowden/NSA surveillance revelations and his own experience at Cisco (#🧐︱research, 2022-08-26).
- **UK Online Safety Bill:** LukaBloomRox warned that some governments were pushing for **abolishment of encryption entirely**, which would be *"the end of online freedom. The entire CanaDAO ecosystem relies on strong and quantum-resistant encryption"* (#💬︱general-chat, 2024-02-03).
- **Quantum-resistant implementation:** LukaBloomRox reported personally testing **Kyber/Dilithium CRYSTAL lattice** algorithms via openquantumsafe.org's OpenSSL provider (#💬︱general-chat, 2024-02-02).
- **Government credential stonewalling:** LukaBloomRox documented personally approaching **all three levels of government** for digitally verifiable credentials:
  > *"I have personally interceded with the Government of Ontario, the Government of Canada through Pierre Poilievre's office… and also with the City of Ottawa. Mostly the telephone/email equivalent of 'blank stares', but I continue to push."*
  > — #💬︱general-chat, 2024-02-07
  
  The fallback strategy: *"We will likely have to release without their support, but perhaps we should still use a reputable KYC partner"* (#💬︱general-chat, 2024-02-23).

---

## 7. Phase 6: LiquidVote Pivot & Identity Focus (October 2023–August 2024)

### Ryan's Challenge (Session 66, October 27, 2023)
RyanCoordinator returned and **challenged the group**: he would only reengage when they could demonstrate real voting capabilities on Verus blockchain. This triggered the most significant pivot:

**New priority order:**
1. Get voting working on Verus testnet with test identities
2. Zero-knowledge verifiable credentials
3. Fix LiquidFeedback server issues

**"LiquidVote"** was registered as an identity on the main Verus chain.

### LiquidVote Name and Domain (Late 2023–Early 2024)
- Name changed from CanaDAO to **LiquidVote** (2023-12-31)
- Domain `liquidvote.ca` acquired, redirecting to `canadao.org`
- LukaBloomRox: *"The new site name I created https://liquidvote.ca redirects to the old site."*

### Verifiable Credentials Deep Dive (May 2024)
Detailed discussions on W3C Verifiable Credentials:
- **Delegation with grace periods** to allow rebuttals against stolen identities
- **"Insipid KYC"** — lightweight sign-up for quick surveys, upgradeable to full identity
- **Credential cookies** — read-only/read-write, placed by external orgs, user controls visibility
- Real-time voting power tracking

### gregoryarago's Critique (May 2024)
Gregory Arago posted a comprehensive critique documenting concerns:
- Only 2–3 people attending working sessions
- No white paper after 2+ years
- Sedition risk never formally addressed in writing
- No funding model

He concluded: *"I cannot currently support CanaDAO, due to insufficient key information & lack of a clear explanation as to how it won't be legally vulnerable from the start."*

### Cdogg's Departure (Early 2024)
Cdogg (Corey), who had run weekly sessions from Session 3 through ~Session 39, departed over a protocol disagreement. He believed CanaDAO couldn't be viable until people adopted secure financial platforms like Bitcoin. Myles argued the two weren't mutually exclusive.

---

## 8. Phase 7: Consolidation & AI-Assisted Development (September 2024–March 2026)

### Infrastructure Challenges
- MangrovesDB (mgdb.io), selected as the SQL-on-blockchain partner, **went dark** as of August 2025
- ChainifyDB licensing was rejected by Professor Dittrich (University of Stuttgart)
- Discussions initiated with an unnamed German university as replacement

### Real-World Political Engagement
- Blain Cellars brought a concrete use case: **"A Better Calgary Party"** needed an engagement platform
- Blain offered: *"If you can get LiquidFeedback up and running… I'll pitch it to the United Conservative Party and the People's Party of Canada, and they will pay you to set up one for their members."* — August 2025

### Vote Smash Presentation (August 2025)
gregoryarago developed and presented **Vote Smash** — a "challenge & consensus formation through claims, voting & discussion" prototype. He also connected with **Plexus** (US/AUS decentralized identity startup), scheduling a demo for the team. gregoryarago had assembled a separate development team and presented Vote Smash as a potential LiquidVote component (#💬︱general-chat, 2025-08-21):
> *"Glad to present to you: Vote Smash."*

Later, gregoryarago also flagged **Votari.app** — a blockchain-based secure voting platform — as a competitor to watch (#💬︱general-chat, 2026-03-11). **Blain Cellars** reconnected with **Ed Dowding** (Represent.me founder) in late 2025 to explore collaboration opportunities (#💬︱general-chat, 2025-10-28).

### Shadow Voting / Shadow Initiative Debate (2024–2025)
The concept of running parallel votes on actual government legislation evolved significantly. **gregoryarago** quoted Myles from an X-Space interview (#💬︱general-chat, 2024-05-02):

> *"In the beginning, we hope to create a shadow initiative, so basically, anything the real government is voting on at different levels we want to federate that down to our system."*

Gregory challenged: *"When I said, 'You're crossing the line between polling & election engineering,' Myles responded: 'Exactly.'"* This tension between advisory polling and actual democratic tooling remained a defining philosophical debate.

LukaBloomRox later clarified the strategy (#💬︱general-chat, 2025-08-01):
> *"The trick is in convincing the government to actually adopt the tool as it means a tectonic shift in the way voting and delegation is done… There is a great feeling of helplessness and abandonment in our younger population and this project could help them feel more hopeful of their country's future by giving them more of a direct hand in guiding it forward. Advisory committees with no power to decide could give way to clusters of actual (and self-proclaimed) experts who take a guiding role and invite others to delegate their vote to them."*

### Partnership Network (2022–2026 Cumulative)
Beyond the core team, a substantial network of contacts and collaboration offers accumulated:

**Academic & Research Partnerships:**
- **Joi Ito** (former MIT Media Lab) joined the Discord (2023-01-07), offered introductions to **Yochai Benkler** (Harvard) and connected the team with **Joshua Tan** (Metagov), who in turn introduced **Manon Revel** (MIT, studying liquid democracy) and **Validator Commons**.
- **Beth Simone Noveck** (GovLab, Northeastern University) — outreach initiated (#🌐︱other-orgs, 2023-01-06).
- **York University Blockchain Community** — heisMar proposed a formal partnership (#🤝︱partnerships, 2022-05-30).
- **Fedimint:** LukaBloomRox reached out to two of the original Fedimint paper authors for collaboration (#💬︱general-chat, 2023-07-22).
- **Peter Kim** introduced the **"Affordable Trustness"** concept and **Align DAO** design for addressing voter apathy through proactive liquid democracy mechanisms (#💬︱general-chat, 2023-01-11).

**Industry & Government:**
- **Developer DAO:** RyanCoordinator proposed governance tooling collaboration (#🤝︱partnerships, 2022-05-16).
- **Canadian Taxpayers Federation:** LukaBloomRox met with **Franco Terrazzano**, who said the *"tool sounds interesting"* but preferred to *"look on from afar… looking for real-world reactions"* (#🌐︱other-orgs, 2023-04-06).
- **Web3 Canada:** Invited to collaborate (#🌐︱other-orgs, 2024-02-23).
- **Joystream DAO:** leet_joy offered CDN partnership — 13 storage nodes, 7 distribution nodes, 4 continents, ~55 TB stored, 5-7M monthly requests (#💬︱general-chat, 2024-01-08). Their DAO CTO offered a technical call.
- **kage92 (Lake Country, BC):** A municipal councillor candidate expressed interest (#💬︱general-chat, 2024-02-06): *"I would like to run for city council and implement this as part of my platform."*
- **internetofvoters.com:** A precursor project that had **abandoned blockchain due to scalability** — the exact problem Verus PBaaS was designed to solve (#🌐︱other-orgs, 2024-04-26).
- **Unnamed business expert:** Approached LukaBloomRox in mid-2025 expressing interest in the project, prompting urgent need for a formal business model (#💬︱general-chat, 2025-08-29).

### Last-Mile Adoption & Universal Accessibility Deep-Dive (February 2025)

In February 2025, LukaBloomRox initiated an extensive series of discussions in #⬜︱macro-ideas exploring how the platform could reach **every Canadian citizen** — including those who are housebound, have disabilities, lack access to technology, or live in remote communities. This became one of the most detailed design threads in the project's history.

#### Last-Mile Voting Without Technology
The central question: *"I want to vote with a verifiable digital credential. Can I do this without any technology at point of voting?"* LukaBloomRox explicitly **disallowed mail-in ballots** (citing LiquidFeedback's own journal on how these can be gamed) and explored alternatives:

- **Paper-based ZKP voting:** Voter brings an offline credential (QR code, smart card, or cryptographic key) to a polling station; the system verifies via ZK proof without revealing identity
- **Encrypted paper ballots with QR codes:** Pre-generated ballots with ZKP commitments, physically deposited and later scanned/verified via blockchain
- **Assisted voting at kiosks:** Offline-capable kiosks with one-time-use passcodes or biometric verification, printing encrypted receipts
> — LukaBloomRox, #⬜︱macro-ideas, 2025-02-01

#### Mobile Election Officers for Housebound Voters
The question was then extended: *"Could the last mile be traversed by a voting authority for shut-in or disabled voters who cannot travel to a point of presence and how could their security be maintained?"* Three approaches were explored:

- **Mobile Election Officers with Verifiable Voting Kits:** Officers travel to the voter's home, hospital, or care facility with an air-gapped, tamper-proof offline voting device, NFC/QR credential scanner, and printer for cryptographically sealed paper ballots
- **Verifiable Paper Ballots with Assisted Collection:** Cryptographic paper ballots in sealed, tamper-evident envelopes, collected and transported by officers to a verification center
- **Blockchain-Backed Mobile Voting Stations:** Mobile kiosks with offline-capable blockchain nodes brought to the voter, with batch processing when reconnected
> — LukaBloomRox, #⬜︱macro-ideas, 2025-02-01

#### Multi-Channel Vote Verification for Non-Tech Voters
Blain Cellars raised the critical follow-up: *"Can they also get verifiable proof of their vote being counted properly?"* This triggered a comprehensive verification design:

- **Physical tamper-proof receipts** with anonymous tracking numbers and cryptographic hashes
- **Community verification kiosks** at libraries, community centers, and government buildings
- **Paper-based mail notification** with tracking number and verification instructions
- **Publicly posted anonymous vote ledgers** in government buildings, libraries, and newspapers
- **Trusted third-party verification** — designated family members, community advocates, or bipartisan observers
- **Secure telephone hotline** for voice-based verification using tracking numbers
- **Witness-based confirmation** — election officials visiting nursing homes, assisted living facilities, and remote communities with printed vote ledgers
- **Braille and accessible verification cards** — embossed Braille for blind voters, large print for low-vision voters, audio verification via dedicated phone line
> — LukaBloomRox and Blain Cellars, #⬜︱macro-ideas, 2025-02-09

#### Tangible Verifiable Digital Credentials (VDCs) for People with Disabilities
A parallel thread explored how **Verus Verifiable Digital Credentials could be made tangible** for citizens who lack smartphones or have disabilities:

- **Metal plates with QR codes:** Stainless steel plates (like crypto cold wallets) — fireproof, waterproof, durable for decades
- **NFC cards:** Tap-to-verify authentication without a smartphone; stored in RFID/Faraday pouches for security
- **Printed paper credentials:** QR code + encoded passphrase on paper, stored in a safe or wallet
- **Biometric-enabled wearables:** Smart bracelets or wearable keychains with fingerprint or voice authentication — designed for quadriplegic, visually impaired, or cognitively impaired users

Specific disability scenarios were documented:

| Scenario | Problem | Solution |
|---|---|---|
| **Mobility limitations** | Cannot travel for in-person verification | Remote VDC verification from home |
| **Visual impairments** | Text-based IDs unreadable | NFC card + screen reader or voice assistant |
| **Fine motor impairments** | Manual handling of IDs, signatures difficult | Wearable tap-to-verify (bracelet/ring/badge) |
| **Cognitive disabilities** | Multi-step processes, PINs, passwords overwhelming | Single tangible scannable VDC (laminated NFC card or metal plate) |
| **Neurodivergent needs** | In-person bureaucratic processes stressful | Pre-issued, simple, permanent tangible credential |
| **Memory issues (dementia)** | Cannot remember credentials | Durable permanent physical credential (wearable or metal plate) |

> — LukaBloomRox, #⬜︱macro-ideas, 2025-02-17

#### Assisted Voting Threat Model
The discussions also produced a comprehensive **threat model for last-mile assisted voting**, covering:

- Voter coercion and vote selling (mitigated by receipt-free cryptographic commitments)
- Fake/sock-puppet votes from deceased or nonexistent voters (ZKP liveness + voter roll audits)
- Election official tampering (decentralized multi-party oversight, public ledger)
- Voter credential theft (multi-factor authentication, one-time-use credentials, tamper-resistant cards)
- Tampered vote collection by mobile officers (ballot encryption with voter-generated ZKP commitments, two-party chain of custody)
- Blockchain manipulation (decentralized validation, redundant physical verification)
- Fake ballot injection (cryptographic commitment verification, vote count ≤ credential count)
- De-anonymization via cross-referencing tracking numbers (decoy votes, mix networks, public tally without vote linking)
> — LukaBloomRox, #⬜︱macro-ideas, 2025-02-09

### AI-Assisted Development Plan (March 2026)
LukaBloomRox announced the intent to extract all Discord content into a structured agentic memory system for an AI coding agent to build implementation specs. This represents the current phase of the project.

### Last Recorded Activity
The last messages in the Discord were from March 2026, with gregoryarago sharing **Votari** (a blockchain voting platform for official elections) and LukaBloomRox preparing for the AI-assisted development phase.

---

## 9. Mission Statement Evolution

| Date | Mission Statement | Source |
|------|-------------------|--------|
| 2022-03-09 | "Provide a next-generation democratic operating system for Canada" | #👉︱start-here |
| 2022-03-09 | "Purpose: Restore Power to the People / Vision: Enable Liquid Democracy / Mission: Build a Civic DAO" | Twitter bio |
| 2022-06-03 | "Core DAO with Canada plugin = CanaDAO" | #📩︱whitepaper, Cdogg |
| 2022-06-08 | "Grassroots community designing liquid democracy models at federal, provincial, municipal levels" | #📩︱whitepaper, Cdogg |
| 2022-08-05 | "Building a decentralized, liquid deliberation & voting system for Canada" | Session 11 |
| 2022-08-12 | "Build a next-generation decentralized democratic web3 operating system for Canada, including deliberation, polling and liquid democracy applications" | Session 12 |
| 2022-08-19 | "Building a decentralized democratic operating system for Canada, including deliberation, polling, and liquid democracy applications" | Session 13 (removed "web3") |
| 2023-10-30 | "Building a decentralized democratic operating system for Canada, including deliberation, polling, and liquid democracy applications" | #⚖︱governance (reconfirmed) |
| 2024-11-12 | "A DAO governance model that can return power and representation to the people of Canada using liquid democracy" | canadao.org description |
| 2023-12-31 | Renamed to **LiquidVote** | #❓︱questions-suggestions |

---

## 10. Architectures Examined and Discarded

| Technology | When Evaluated | Why Rejected | Source |
|------------|---------------|--------------|--------|
| **Aragon Client** | Oct 2022 | Too complex for broad participation; DAO structure problems; Aragon Court not maintained | WS21-22; #⚖︱governance |
| **Snapshot** | Oct–Nov 2022 | Not user-friendly enough for mass public use | WS22-25 |
| **Radix DLT** | Nov–Dec 2022 | Notoros dropped Radix support; Scrypto would prevent loose coupling; ideological concerns | #⌨︱software-dev |
| **Converso** | Apr 2022 | Centralized, non-blockchain; dodged scalability/privacy questions | #⌨︱software-dev |
| **AERGO** | Jan 2023 | DPoS consensus (oligarchy risk); hints of restricted access; "anathema to our stated values" | #⌨︱software-dev |
| **CovenantSQL** | Jan 2023 | DPoS, Chinese origin, susceptible to oligarchical influence | #Database on the Blockchain |
| **IBM Blockchain DB** | Jan 2023 | Required modifying 4,000 lines of PostgreSQL core — too invasive | #Database on the Blockchain |
| **Credereum** | Jan 2023 | Centralized; covert channel risk in Merkle proofs; can't rewind state | #Database on the Blockchain |
| **BigchainDB** | Nov 2022 | Stand-alone, MongoDB-focused, key-value only | #Database on the Blockchain |
| **Decidim** | Dec 2022 | Built on Ruby on Rails (cumbersome, high maintenance) | #⌨︱software-dev |
| **Represent.me** | Dec 2022 | Informational value only; no KYC; not suitable as platform | WS28-30 |
| **ChainifyDB** | Apr 2023 | Professor Dittrich (Stuttgart) rejected licensing request | #💬︱general-chat |
| **MangrovesDB** | Selected 2023; failed 2025 | Partner went dark; no longer reachable | #Database on the Blockchain |
| **Proof of Humanity (Sybil)** | Sep 2022 | Masks identity insufficiently; centralized video verification | #DID |
| **Worldcoin** | Aug 2022 | MPC iris-scanning; Verus ZKP deemed superior for user control | #🌐︱other-orgs |
| **Solidity (alone)** | Jun 2022 | More hackable coding patterns; Vyper preferred for security; ultimately superseded by Verus L1 primitives | #⌨︱software-dev |

---

## 11. Architectures Ultimately Chosen

### Blockchain Layer: Verus (VerusCoin)
**Selected January 2023.** Chosen for:
- L1 identity at consensus level (not smart contract based)
- Fair launch (no premine, no VCs, no dev rewards)
- PBaaS for fractal chain scaling
- 50% PoW / 50% PoS hybrid consensus
- Native ZK-SNARK transactions (from Zcash lineage)
- Quantum resistance via Falcon-512
- Decentralized bridge to Ethereum
- Human-readable hierarchical identities

### Core Application: LiquidFeedback (ported/extended)
**Selected July 2022.** The deliberation/voting engine providing:
- Schulze beatpath ranked-choice voting
- Phased deliberation model
- Initiative maturity process
- Minority voice protection algorithms
- Democratic revision control ("GitHub mode" for legislation)

### Identity: Verus ID + Off-chain KYC + ZK Proofs
**Evolved 2022–2024.** Architecture:
- VerusID for on-chain self-sovereign identity
- Hierarchical sub-IDs under LiquidVote namespace
- Off-chain KYC partner for humanity verification
- ZK proofs to overcome LiquidFeedback's open ballot limitation
- W3C Verifiable Credentials standard compliance
- Badge-based credential system with certificate authority trust model

### Polling Layer: Vocdoni (Evaluated, Not Selected)
**Evaluated November 2022.** Vocdoni was validated as user-friendly with email-based whitelisting, proven at scale (FC Barcelona elections), and ID-agnostic. However, it was **not selected** for the final stack — LiquidFeedback's polling mode and the three-tier voting architecture (shared/dedicated/ephemeral chains) cover all lightweight polling needs without requiring a second voting backend.

### Database: SQL-on-Blockchain (partner TBD)
**Architecture defined, partner lost.** ChainifyDB-style WLC consensus on unmodified PostgreSQL was the target. MangrovesDB was selected but went dark. German university discussions ongoing as of August 2025.

### Front-End: Angular/TypeScript + Cordova
**Prototyped December 2022.** Dynamic real-time updates, WCAG 2.1 accessibility, The Graph for GraphQL indexing of on-chain data.

---

## 12. Key People and Roles

| Name | Handle(s) | Role | Active Period |
|------|-----------|------|---------------|
| Kyle Kemper | Kemper \| Degent General | Founder, author of Booklet #1, public face | 2022–present |
| Corey | Cdogg | Community Lead, ran WS3–39, Twitter/meeting coordinator | 2022-06 to 2024-02 |
| Myles Dear | LukaBloomRox, mdear | Technical Lead, software architect, 28+ years experience | 2022-05 to present |
| Judy | Gramma'J | Researcher, archivist, meeting facilitator, categorized all Discord posts | 2022-06 to present |
| Ryan | RyanCoordinator | Early contributor, Snapshot tester, accountability voice | 2022-05 to 2024-08 (intermittent) |
| Chris | Monkins | Verus community developer, Verus technical expert | 2023-01 to 2023-10 |
| Darcy | deeehm, DM | Technical contributor, Verus testing, IPFS/OrbitDB | 2023-01 to 2023-04 |
| Blain | Blain Cellars | Political association chair, LiquidFeedback hosting, real-world use cases | 2022-10 to present |
| Gregory | gregoryarago | Constructive critic, Vote Smash developer, Plexus connection | 2022-06 to present |
| ARK-RAY | ARK-RAY | First whitepaper outline draft | 2022-09 |
| Soroush Raigani | | Whitepaper contributor | 2022-09 |
| Ed Dowding | goodtech | Creator of Represent.me, guest presenter | 2022-12 |
| sc0tt | sc0tt | Quadratic voting article, governance contributions | 2022-06 |
| Oasis Cover Band | Oasis Cover Band | Front-end prototype developer | 2022-12 to 2023-01 |
| Peter Kim | Peter Kim | Radix/AlignDAO, proactive liquid democracy concepts | 2023-01 |

---

## 13. Academic Research & External Contacts

### Researchers Contacted
| Person | Affiliation | Topic | Date |
|--------|-------------|-------|------|
| Markus Brill | University of Warwick | Fractional/ranked delegation models | Jan 2023 |
| Huang Lin | Former CTO, Suterusu | Identity-based encryption | Aug 2022 |
| Bryan Ford | EPFL | Proofs of personhood | Aug 2022 |
| Andrew C. Meyers | Cornell (CIVS) | Voting systems | Dec 2022 |
| Jay Behrens | LiquidFeedback | Schulze method reference | Dec 2022 |
| Hellen Nissenbaum | Cornell Tech | Ethics of digital public goods | Jan 2023 |
| Joi Ito → Yochai Benkler | MIT Media Lab / Harvard | Introduction offered | Jan 2023 |
| Joshua Tan | Metagov | Validator Commons | Jan 2023 |
| Manon Revel | MIT | Liquid democracy research | Jan 2023 |
| Nathaniel | NotebookLabs | ZK-proof identity | Aug–Oct 2022 |
| Navid Haghighat | MangrovesDB (mgdb.io) | Distributed PostgreSQL | Oct 2024 |
| Prof. Dittrich | University of Stuttgart | ChainifyDB licensing | Apr 2023 |
| Herman Schoenfeld | Sphere10 Labs | BlockchainSQL, centralized-first approach | Dec 2022 |

### Key Papers Studied
- Blum & Zuber, "Liquid Democracy: Potentials, Problems, and Perspectives" — core theory
- Brill et al., "Liquid Democracy with Ranked Delegations" — fractional delegation
- Schulze, "A New Monotonic, Clone-Independent, Single-Winner Election Method" — ranked choice
- Adler, "Liquid Democracy in Deutschland" (2018) — German implementation analysis
- Nathan et al., "Blockchain Meets Database" (IBM, PVLDB 2019)
- Schuhknecht et al., "ChainifyDB" (2019) — WLC consensus
- El-Hindi et al., "BlockchainDB" (PVLDB 2019)
- Sharma et al., "Blurring the Lines / Fabric++" (SIGMOD 2019)
- Ford, "Identity and Personhood in Digital Democracy" (EPFL)
- Benkler & Nissenbaum, "Commons-Based Peer Production and Virtue"

---

*This history document was compiled from 3,301 Discord messages across 98 channels, 50 PDF meeting minutes, and 42+ working session records spanning March 2022 to March 2026.*
