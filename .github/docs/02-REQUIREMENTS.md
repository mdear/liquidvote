# LiquidVote Requirements Document

> **Document Purpose:** Distilled, current requirements for the LiquidVote platform — the value proposition layer built on top of [LiquidFeedback](https://liquidfeedback.org). This captures the latest consensus from ~4 years of community deliberation, research, and iterative refinement.
>
> **Relationship to LiquidFeedback:** LiquidVote does not replace LiquidFeedback. It extends it with decentralized identity, blockchain-backed integrity, secret ballots via ZK proofs, hierarchical geographic/jurisdictional scoping, gamified civic education, and accessibility features that enable LiquidFeedback to scale from party-internal use to nationwide citizen participation.
>
> **Requirement IDs:** Prefixed by category (MSN=Mission, GOV=Governance, ID=Identity, DEL=Delegation, DLB=Deliberation, VOT=Voting, INF=Infrastructure, ACC=Accessibility, SEC=Security, LEG=Legal, FND=Funding, UX=User Experience)

---

## Table of Contents

1. [Mission & Vision](#1-mission--vision)
2. [Governance Model Requirements](#2-governance-model-requirements)
3. [Identity & Authentication Requirements](#3-identity--authentication-requirements)
4. [Delegation Requirements](#4-delegation-requirements)
5. [Deliberation Requirements](#5-deliberation-requirements)
6. [Voting & Ballot Requirements](#6-voting--ballot-requirements)
7. [Infrastructure Requirements](#7-infrastructure-requirements)
8. [Accessibility Requirements](#8-accessibility-requirements)
9. [Security Requirements](#9-security-requirements)
10. [Legal & Compliance Requirements](#10-legal--compliance-requirements)
11. [Funding & Sustainability Requirements](#11-funding--sustainability-requirements)
12. [User Experience Requirements](#12-user-experience-requirements)
13. [Open Questions & TBDs](#13-open-questions--tbds)

---

## 1. Mission & Vision

### MSN-001: Mission Statement
**Building a decentralized democratic operating system for Canada, including deliberation, polling, and liquid democracy applications.**
> Source: Working Session 13 (Aug 2022), reconfirmed #⚖︱governance (Oct 2023)

### MSN-002: Vision Statement
Build and deploy a politically-agnostic, resilient, secure governance platform that can scale to represent the will and interest of all Canadians, while providing an open-source governance ecosystem for the world.
> Source: Working Session 12 (Aug 2022)

### MSN-003: Core Values
- Transparent operations
- Individual privacy (user-controlled disclosure)
- Self-sovereignty
- Free and Open Source Software (FOSS)
- Censorship resistance
- Political neutrality / moral agnosticism of infrastructure
> Source: Working Session 1 (May 2022)

### MSN-004: Two-Entity Model
The system MUST be designed as a generic, nation-agnostic core platform with Canada as the first "plugin." The architecture MUST support other nations adopting their own instances.
> Source: Working Session 4 (Jun 2022), #📩︱whitepaper

### MSN-005: 3-Tier Geographic Architecture
The system MUST support a three-tier hierarchy:
- **Base tier:** Universal/nation-agnostic platform
- **Country tier:** Canada-specific policies, legislation feeds, jurisdictions
- **Regional tier:** Provincial/municipal scoping
> Source: Working Session 9 (Jul 2022)

### MSN-006: Longevity
The system SHOULD be designed with a 100-year operational horizon in mind, prioritizing durability of data formats, governance protocols, and infrastructure choices.
> Source: #💬︱general-chat, LukaBloomRox, Apr 2023

---

## 2. Governance Model Requirements

### GOV-001: Liquid Democracy as Primary Model
The system MUST implement liquid democracy with all four foundational properties defined by Blum & Zuber:
1. **Direct Democratic Component** — citizens can vote directly on all policy issues
2. **Flexible Delegation** — delegation per-issue or per-policy-area to trusted experts
3. **Meta-Delegation** — delegates can re-delegate received votes (transitive delegation)
4. **Instant Recall** — citizens can retract delegation at any time
> Source: Liquid Democracy PDF (Blum & Zuber); #🧐︱research

### GOV-002: Three Pillars
The platform MUST support three distinct but integrated functions:
1. **Deliberation** — structured discussion before voting
2. **Polling** — lightweight opinion gathering
3. **Liquid Democracy Voting** — binding decisions with delegation
> Source: #📩︱whitepaper, Cdogg, Sep 2022

### GOV-003: Shadow Parliament
The system SHOULD support automatic federation of current government bills/initiatives into the platform, allowing citizens to deliberate and vote on actual legislation at federal, provincial, and municipal levels as a parallel "shadow parliament."
> Source: #🧐︱research, LukaBloomRox, Jan 2023; #💬︱general-chat, Aug 2025

### GOV-004: Dual Power Structure
The platform operates alongside existing government, not replacing it. The system MUST be designed as a civic engagement tool, not a rival government.
> Source: Working Session 1 (May 2022); Session 5 (Jun 2022)

### GOV-005: Nested Jurisdictional Containers
The system MUST support nested hierarchical scoping: voting region → city → province → national → global. Issues MUST be visible based on geographic/jurisdictional relevance to the user.
> Source: Working Session 30 (Dec 2022); Working Session 36 (Feb 2023)

### GOV-006: Reputation System (Advisory Only)
The system MAY implement a reputation/credibility scoring system. Reputation scores MUST be:
- Advisory only — MUST NOT have behavioral consequences (e.g., banning)
- Subjective and time-limited (rolling year average)
- Tag-annotated (e.g., high Environmental credibility, low Foreign Policy credibility)
- Decoupled from voting power
> Source: #⚖︱governance, LukaBloomRox, Apr 2024; Gramma'J opposition noted

### GOV-007: Apathy Safeguards
The system MUST implement mechanisms to combat delegation apathy (the "super-delegate" problem observed in German Pirate Party's LiquidFeedback):
- Quarterly mandatory personal vote requirement
- "Radioactive decay" — voting power decreases if inactive (from Represent.me)
- Dashboard showing delegation concentration metrics
> Source: #💬︱general-chat, LukaBloomRox, Apr 2023; WS28 Ed Dowding

---

## 3. Identity & Authentication Requirements

### ID-001: Self-Sovereign Identity
Users MUST have full control over their own identity. No central authority MAY revoke, modify, or inspect identity without user consent.
> Source: Working Session 1 (May 2022)

### ID-002: On-Chain Identity
Identity MUST be stored on a decentralized distributed ledger (specifically Verus blockchain via VerusID).
> Source: #🧐︱research, LukaBloomRox, Oct 2022

### ID-003: Anonymous Voting
It MUST be impossible to determine a signer's real-world identity by examining the encrypted data of their vote. ZK proofs MUST enable "I am a citizen of Canada" assertions without revealing identity.
> Source: #🧐︱research, LukaBloomRox, Oct 2022; WS67 (Oct 2023)

### ID-004: No Back Doors
There MUST be no back doors, skeleton keys, or master keys in the identity system. No central authority.
> *"NO BACK DOORS FOR CANADAO. Period."*
> Source: #🧐︱research, LukaBloomRox, Jun 2024

### ID-005: No Key Recovery
Private keys MUST NOT be recoverable by any party (to eliminate this attack vector). Identity recovery MUST use alternative mechanisms (e.g., Verus multisig recovery).
> Source: #🧐︱research, LukaBloomRox, Oct 2022

### ID-006: Hierarchical Identity Namespace
Identities MUST follow a hierarchical namespace: `LiquidVote@` → `username.LiquidVote@`. Sub-organizations get nested IDs: `LiquidVote.CityOfOttawa@` → `voter.LiquidVote.CityOfOttawa@`.
> Source: Working Session 33 (Jan 2023); #⌨︱software-dev

### ID-007: Badge/Credential System
The identity system MUST support:
- Badges/metadata at private or public levels
- Credentials placed by external organizations (universities, professional bodies, government)
- User-controlled visibility of credentials
- Optional revocation dates on badges
- W3C Verifiable Credentials standard compliance
> Source: #🧐︱research, Oct 2022; WS36 (Feb 2023); #📝︱working-session-notes, May 2024

### ID-008: Liveness Bit
Each identity MUST have a liveness indicator. Only approved authorities (e.g., coroner's office via multisig) can set an identity to "dead," preventing deceased identities from being used for voting.
> Source: Working Session 36 (Feb 2023)

### ID-009: Multiple Public Identities
The system SHOULD support multiple public identities from one private identity (different "hats" for different contexts).
> Source: #🧐︱research, LukaBloomRox, Oct 2022

### ID-010: Quantum Resistance
The identity system MUST use quantum-resistant cryptographic algorithms (lattice-based crypto, Falcon-512).
> Source: #🧐︱research, Oct 2022; Verus Falcon-512 support

### ID-011: Tiered KYC ("Insipid KYC" to Full Government)
The system MUST support multiple tiers of identity verification:
1. **Insipid KYC** — lightweight sign-up for quick surveys (email verification level)
2. **Community KYC** — verified by community members (hockey club, faith group)
3. **Professional KYC** — verified by licensed organizations
4. **Government KYC** — full identity verification via trusted partners (e.g., valu.earth)
> Source: #📝︱working-session-notes, May 2024; WS36 (Feb 2023)

### ID-012: Delegation Cookies
Verifiable credential "cookies" MUST encode delegation relationships:
- Read-only or read-write permissions
- Placed by external organizations
- User controls visibility and revocation
- Grace periods to allow rebuttals against stolen identities
> Source: #📝︱working-session-notes, May 2024

### ID-013: PII Device-Local Storage & Encrypted Backup
All personally identifiable information (PII) — including private keys, seed phrases, KYC documents, real name, contact information, and geolocation proof data — MUST be stored exclusively on the user's device, encrypted at rest with AES-256-GCM. Encryption keys MUST be derived from a user knowledge factor (PIN/passphrase) combined with a device-bound hardware key (Android Keystore / iOS Secure Enclave). PII MUST NOT be transmitted to any server, chain, or third party. The system MUST provide an encrypted backup mechanism that is **local-only by default** (saved to device storage). Users MAY opt in to export the encrypted backup file to cloud services (Dropbox, Google Drive, iCloud, etc.) at their own discretion; the app MUST NOT connect to cloud APIs directly. The backup file MUST be encrypted with a user-chosen passphrase (not device-bound) so it can be restored on a replacement device. On-chain data (VerusID, badges, delegation graph, votes, deliberations) is NOT included in the backup as it is recoverable from the chain.
> **Status:** Designed — see 04-PROTO_DESIGN.md §1.4.
> Source: PIPEDA compliance; Verus Mobile privacy policy; LiquidVote architectural principle, Mar 2026

---

## 4. Delegation Requirements

### DEL-001: Topic-Based Delegation
Users MUST be able to delegate their vote on a per-topic/per-policy-area basis. A user MAY delegate their Environmental vote to one delegate and their Education vote to another.
> Source: Peter Kim, #DID KYC discussion, Jan 2023

### DEL-002: Fractional Delegation (TBD)
The system SHOULD support subdividing votes among multiple delegates (e.g., 40% to delegate A, 60% to delegate B on a given topic).
> **Open Question:** Does fractional delegation make the system capital-driven rather than one-person-one-vote? Requires further analysis.
> Source: #🧐︱research, LukaBloomRox, Jan 2023; Markus Brill correspondence

### DEL-003: Transitive Delegation (Meta-Delegation)
Delegates MUST be able to re-delegate received votes to further delegates (A→B→C). The original voter retains instant recall at all times.
> **Open Question:** In an A→B→C chain, does C get 3 votes or 2? Specification needed.
> Source: GOV-001 (Blum & Zuber property III); Snapshot testing, Nov 2022

### DEL-004: Instant Recall
A citizen MUST be able to revoke any delegation at any time, with the revocation taking effect immediately.
> Source: GOV-001 (Blum & Zuber property IV)

### DEL-005: Automatic Reclamation
If a delegator casts a direct vote on an issue, their voting power is automatically reclaimed from the delegate for that issue only.
> Source: #Snapshot, RyanCoordinator, Nov 2022

### DEL-006: Delegate Accountability
The system MUST provide transparency into how delegates vote with delegated power. Representatives' voting records MUST be publicly viewable.
> Source: #⚖︱governance, LukaBloomRox, Apr 2022

### DEL-007: Delegation Suspension
If a delegate's identity is compromised, their delegations MUST be suspendable with a grace period for rebuttals. During suspension, their voting power is reduced.
> Source: Peter Kim KYC discussion, Jan 2023; #📝︱working-session-notes, May 2024

### DEL-008: Delegation Reward Economics
When a voter delegates, 25% of their staking reward MUST flow up the delegation chain using geometric decay (half-life = 1 hop). Direct delegates (hop 1) MUST receive the largest share. Voters who vote directly MUST keep 100% of their staking rewards. The delegation reward system MUST be computed from the public delegation graph and MUST NOT depend on ballot content (preserving secret ballot compatibility).
> **Status:** Designed — see 04-PROTO_DESIGN.md §2.4 for the full model.
> Source: #📝︱working-session-notes, LukaBloomRox, Jun 2023; #💬︱general-chat, LukaBloomRox, Feb 2025

---

## 5. Deliberation Requirements

### DLB-001: LiquidFeedback Deliberation Model
The system MUST implement LiquidFeedback's phased deliberation model:
1. **Discussion phase** — participants discuss and refine initiatives
2. **Verification phase** — initiatives mature and supporters are counted
3. **Voting phase** — ranked-choice voting with Schulze method
4. **Result phase** — winners determined and published
> Source: LiquidFeedback white paper; #Liquid Democracy

### DLB-002: Initiative Addition
During the discussion phase, any qualified participant MUST be able to add competing initiatives to an issue, ensuring badly-worded questions can be improved or alternatives proposed.
> Source: LiquidFeedback "polling mode"; #Deliberation, Sep 2022

### DLB-003: Voter Qualification Quizzes
Initiative creators SHOULD have the right to add "prerequisites" — quizzes or course completions that encode the expected level of understanding required before a person can vote on that issue.
> Source: #⚖︱governance, LukaBloomRox, Jun 2022 & Apr 2024

### DLB-004: Minority Voice Protection
The system MUST implement algorithmic sorting that ensures minority perspectives are surfaced, while filtering out "noisy minorities" who game the system.
> Source: #Liquid Democracy, Gramma'J, Nov 2022

### DLB-005: Real-Time Sentiment Indicators
The deliberation platform SHOULD display real-time sentiment indicators during discussions.
> Source: Working Session 12 (Aug 2022)

### DLB-006: STOP Button
A quorum of 25% of active participants SHOULD be able to halt a debate if it becomes unproductive.
> Source: Working Session 12 (Aug 2022)

### DLB-007: Courseware-as-Code
Political training courseware MUST be maintained as Markdown/Sphinx RST files, version-controlled via LiquidFeedback's "GitHub mode" (democratic revision control). Course evaluation follows an issue/PR model.
> Source: #📝︱working-session-notes, LukaBloomRox, Jun 2023

### DLB-008: Four Levels of Participation
The system SHOULD support progressively deeper engagement:
1. **Information** — read-only access to issues and results
2. **Consultation** — respond to surveys/polls
3. **Cooperation** — participate in deliberation
4. **Decision** — full voting rights
> Source: #💬︱general-chat, LukaBloomRox/Blain Cellars, Jan 2023

---

## 6. Voting & Ballot Requirements

### VOT-001: One Person, One Vote
Each verified identity MUST have exactly one vote per issue. The system MUST prevent double-voting through blockchain-enforced uniqueness.
> Source: Working Session 2 (Jun 2022); Peter Kim KYC discussion, Jan 2023

### VOT-002: Secret Ballot Support
The system MUST support secret ballots (unlike LiquidFeedback's open-only model). This is achieved through ZK proofs that verify voter eligibility without revealing voter identity.
> Source: #🧐︱research, LukaBloomRox, Dec 2022 (the key breakthrough)

### VOT-003: Open Ballot Support
The system MUST also support open/verifiable ballots for contexts where transparency is preferred.
> Source: LiquidFeedback white paper; #Liquid Democracy

### VOT-004: Ranked-Choice Voting (Schulze Method)
The system MUST implement the Schulze beatpath method for ranked-choice ballot counting.
> Source: #🧐︱research, LukaBloomRox, Dec 2022; LiquidFeedback

### VOT-005: Declining Ballot
The system MUST allow voters to formally decline their ballot (counted in official results, distinct from abstaining).
> Source: #🧐︱research, Jan 2023

### VOT-006: Spoiled Ballot
The system MUST model the concept of spoiled ballots.
> Source: #🧐︱research, Jan 2023

### VOT-007: Voting Period
The default voting period SHOULD be one week (to accommodate stuck transactions and ensure broad participation).
> Source: #Deliberation, Sep 2022

### VOT-008: Multi-Channel Result Publication
Voting results MUST be published through multiple independent channels for verifiability.
> Source: LiquidFeedback white paper; #Liquid Democracy, Sep 2022

### VOT-009: Geofenced Issue Presentation
Issues MUST be presented to voters based on their geographic/jurisdictional relevance. Location SHOULD be determined via FOAM or similar decentralized location services.
> Source: Working Session 36 (Feb 2023); Working Session 42 (Mar 2023)

---

## 7. Infrastructure Requirements

### INF-001: Verus Blockchain
The primary blockchain MUST be Verus (VRSC), leveraging:
- L1 identity at consensus level
- PBaaS for fractal chain creation
- 50% PoW / 50% PoS hybrid consensus
- Native ZK-SNARK transactions
- Decentralized bridge to Ethereum
> Source: Working Session 33 (Jan 2023); #Verus

### INF-002: Per-Instance Voting Chains
Each significant voting event SHOULD launch an ephemeral Verus PBaaS sub-chain. After voting concludes, results are archived to the database with a 32-byte proof point (notarization), and the chain is abandoned. Specific requirements:
- Chain MUST be launched via protocol-level transaction (no smart contract coding)
- Voters MUST be able to stake on the voting chain, securing the election through their own participation
- Chain MUST operate with independent bandwidth, isolated from congestion on other chains
- Chain MUST be periodically notarized to the parent chain by the decentralized miner/staker network
- After abandonment, the 32-byte notarization + archived database MUST be sufficient to prove the integrity of all votes permanently
- Chain lifecycle MUST support configurable end blocks (finite-life chains) for time-bounded elections
- Chain launch cost (currently 10,000 VRSC) MUST be factored into the platform's operating budget
> Source: #Verus, Mike Toutonghi meeting, Apr 2023; Verus Vision Paper §3.1, §3.3

### INF-002a: Fractal Chain Hierarchy
Voting chains SHOULD be organized in a fractal hierarchy matching Canada's jurisdictional structure: national chain → provincial chains → municipal chains. Each level MUST support independent chain launches, and notarizations MUST flow upward through the hierarchy to the main Verus chain. The system MUST support concurrent operation of chains at all jurisdictional levels without bandwidth interference.
> Source: #Verus, Apr 2023; Verus Vision Paper §3.1; community architectural consensus

### INF-002b: Cross-Chain Notarization and Verification
All voting chain results MUST be anchored to the parent chain via cryptographic notarizations. Any citizen MUST be able to independently verify that archived vote data matches the on-chain proof point, without requiring the original voting chain to still be running. Verification tooling MUST be provided as part of the open-source platform.
> Source: #Verus, Mike Toutonghi meeting, Apr 2023

### INF-003: SQL-on-Blockchain Database
LiquidFeedback's PostgreSQL database MUST be uplifted to a distributed, blockchain-backed database. The target architecture is ChainifyDB-style WLC consensus on unmodified PostgreSQL.
> **Status:** Partner TBD (MangrovesDB went dark; German university discussions ongoing)
> Source: #Database on the Blockchain, Jan 2023

### INF-004: Write-Once-Read-Many
The database consensus layer MUST enforce write-once-read-many semantics. DELETE/UPDATE operations on voting data MUST be excluded from consensus to prevent history rewriting.
> Source: #Database on the Blockchain, LukaBloomRox, Jan 2023

### INF-005: Decentralized Node Hosting
Production infrastructure nodes MUST be hosted in private homes rather than cloud data centers, to resist centralized shutdown by bad state actors. The platform MUST target ≥200 infrastructure nodes across ≥10 Canadian provinces plus ≥5 international nodes by production launch. Temporary cloud resources (Digital Ocean) MAY be used for surge capacity during nationwide referendums only.
> Source: #⌨︱software-dev, LukaBloomRox, May 2024; Censorship resistance analysis (04-PROTO_DESIGN.md §8.4)

### INF-006: Free and Open Source
All platform code MUST be free and open source. Users must be able to inspect how votes are counted.
> Source: Working Session 1 (May 2022); Working Session 30 (Dec 2022)

### INF-007: Censorship Resistance
The system MUST be designed to resist censorship by any government, corporation, or individual. No single point of failure or control. Quantified target: ≥200 geographically distributed nodes for minimum viable censorship resistance; ≥1,000 for sovereign-grade resistance (see 04-PROTO_DESIGN.md §8.4 for threat analysis).
> Source: Working Session 1 (May 2022); MSN-003; Node economics analysis

### INF-008: Cross-Chain Bridge
The system MUST support cross-chain asset movement via Verus's decentralized bridge to Ethereum (and potentially other chains via bounties like Solana).
> Source: #Bridge, Jan 2023

### INF-009: Supplementary Media Storage (Conditional)
The distributed database (INF-003) handles all structured content (deliberation threads, courseware text, delegation graphs, vote results). For **large binary media** (AI-rendered video courseware, scanned documents) that are poorly suited to relational databases, the system MAY integrate a distributed storage protocol such as IPFS or Arweave as a supplementary CDN. If used:
- Media storage MUST be censorship-resistant and not dependent on any single cloud provider
- Pinning/hosting infrastructure SHOULD be community-operated (home-hosted nodes preferred)
- This is an optimization for media delivery, not a core architectural dependency
> Source: RyanCoordinator, deeehm, Monkins — #🌐︱other-orgs, May 2022–Feb 2023; superseded in part by distributed database decision

### INF-010: No Backdoors or Tracing Keys
The system MUST NOT incorporate any backdoors, tracing keys, master keys, or skeleton keys at any layer. Government-mandated backdoor legislation (e.g., Bill C-26, UK Online Safety Bill) MUST NOT be accommodated. All encryption MUST be end-to-end with no recovery mechanism for lost keys.
> Source: LukaBloomRox, #🧐︱research, Aug 2022 and Jun 2024 — *"NO BACK DOORS FOR CANADAO. Period."*

### INF-011: Merge-Mining Support
Infrastructure nodes MUST be capable of merge-mining up to 22 PBaaS chains simultaneously without splitting hash power, as per the Verus protocol. During national referendums (339 chains), the platform MUST organize miners into bands of ≤22 chains each, with ≥3× redundancy per band.
> Source: Verus PBaaS documentation; 04-PROTO_DESIGN.md §8.2

### INF-012: Voter-Staker PoS Security
On all voting chains, the LiquidVote mobile app MUST enable staking by default for participating voters. The voters themselves MUST serve as the PoS validator population for their riding chain, consistent with the Verus Vision Paper's "voters are stakers" security model.
> Source: Verus Vision Paper §3.1, §3.3.2; 04-PROTO_DESIGN.md §8.3

### INF-013: Four Node Classes
The system MUST support four distinct node classes: (1) infrastructure nodes (24/7 full nodes in homes), (2) dedicated mining devices (PoW-only, CellHasher rigs/SBCs), (3) voter nodes (transient PoS during voting), (4) cloud surge nodes (temporary, peak events only). See 04-PROTO_DESIGN.md §8.1 for specifications.
> Source: Node economics analysis, 2026

---

## 8. Accessibility Requirements

### ACC-001: Mobile Device Support
The system MUST be deployable and functional on limited-capacity mobile devices.
> Source: #🧐︱research, LukaBloomRox, Oct 2022

### ACC-002: Non-Technology User Support
The system MUST support users without smartphones or computers through:
- Mobile Election Officers with verifiable voting kits (air-gapped, tamper-proof offline devices)
- Paper QR-code receipts verifiable against the blockchain
- Community kiosks at libraries, faith groups, veteran's clubs, senior's support organizations, community centers
- Telephone hotlines for voice-based vote verification
- Blockchain-backed mobile voting stations for remote, housebound, or shut-in voters
- Encrypted paper ballots with QR-code ZKP commitments
- Printed anonymous vote ledgers posted in public locations (government buildings, libraries, newspapers)
- Witness-based confirmation via election officials visiting nursing homes, assisted living facilities, and remote communities
> Source: #⬜︱macro-ideas, LukaBloomRox, Feb 2025; #🧐︱research, LukaBloomRox, Oct 2022; #🆔︱DID, LukaBloomRox, Oct 2022

### ACC-003: Physical Credential Options
The system MUST support tangible Verus Verifiable Digital Credential (VDC) formats for users who lack smartphones or have disabilities:
- **Metal plates with QR codes** — stainless steel, fireproof, waterproof, durable for decades (like crypto cold wallets)
- **NFC tap-to-verify cards** — stored in RFID/Faraday pouches for security; no smartphone required
- **Printed paper credentials** — QR code + encoded passphrase, storable in a safe or wallet
- **Biometric-enabled wearables** — smart bracelets, rings, or keychains with fingerprint or voice authentication for quadriplegic, visually impaired, or cognitively impaired users
- **Braille and large print** verification receipts and credential materials
- **Sign language avatars** (e.g., Signapse AI) for video content and platform instructions
- **Cognitive simplification** — automatic rendering of content to cognitively simpler versions, triggered by a medical badge on the citizen's digital identity
- **Screen reader and voice assistant compatibility** — NFC cards scannable with voice confirmation of credentials
> Source: #⬜︱macro-ideas, Feb 2025; #⬜︱macro-ideas, Jul 2023; #🧐︱research, Oct 2022

### ACC-004: WCAG & AODA Compliance
The web interface MUST comply with **WCAG 2.1 AA** accessibility standards at minimum. The project SHOULD aspire toward **WCAG 3.0** compliance as the W3C specification matures. For Ontario-based deployments, the system MUST comply with the **Accessibility for Ontarians with Disabilities Act (AODA)** and its Integrated Accessibility Standards Regulation (IASR). Compliance considerations include:
- Screen reader support (Angular ARIA directives)
- Full keyboard navigation (focus management, skip links)
- Color contrast (high-contrast theme option, WCAG 2.1 AA ratios)
- Bilingual support (English/French via Angular i18n)
- Font scaling (relative units — rem/em)
- Cognitive load (plain language, reading level ≤ Grade 8)
- Descriptive audio tracks for all video content
- Closed captioning for all video content

> WCAG 3.0's section-by-section maturity tracking model was referenced early in the project (July 2022) as a model for how the project itself should track its own deliverable status.
> Source: #⌨︱software-dev, Nov 2022; #governance, LukaBloomRox, Jul 2022

### ACC-005: Highly Simple User Experience
The system MUST be **"HIGHLY simple"** for end users. Complexity must be hidden behind intuitive interfaces.
> Source: Working Session 10 (Jul 2022)

### ACC-006: Last-Mile Vote Verification
The system MUST provide **multiple non-technology verification channels** so that every voter — including those who are housebound, lack technology, or have disabilities — can independently confirm that their vote was cast, included in the tally, and counted correctly:
- Physical tamper-proof receipts with anonymous tracking numbers and cryptographic hashes
- Community verification kiosks at libraries, community centers, and government buildings
- Paper-based mail notification with tracking number and verification instructions
- Publicly posted anonymous vote ledgers (government buildings, libraries, newspapers, radio broadcasts)
- Secure telephone hotline for voice-based verification using anonymous tracking numbers
- Trusted third-party/proxy verification (designated family member, community advocate, or bipartisan observer)
- Post-election mailed confirmation letters with tracking number, vote status, and contact for raising concerns
> Source: #⬜︱macro-ideas, LukaBloomRox and Blain Cellars, Feb 2025

### ACC-007: Assisted Voting Security
The system MUST ensure that **last-mile assisted voting** (via mobile election officers, community workers, or family proxies) maintains full security, privacy, and verifiability:
- Election officers MUST NOT be able to see or alter the vote (cryptographically sealed ballots)
- Tamper-evident physical seals and QR-code tracking on all transported ballots
- Two-party verification chain of custody for any assisted vote collection
- Voters MUST be able to invalidate their vote if they suspect coercion
- Bipartisan or independently monitored election officers
- Vote verification period allowing voters to confirm vote integrity before final tallying
> Source: #⬜︱macro-ideas, LukaBloomRox, Feb 2025

### ACC-008: Community Support Infrastructure
The system MUST be designed to support **community-based access points** for citizens who do not own personal technology:
- Faith-based groups, senior's support organizations, veteran's clubs, and local libraries MUST be able to serve as facilitated participation points
- The technology MUST lend itself to supervised, shared-device use cases
- No mail-in ballots (explicitly rejected due to gaming vulnerabilities; ref: LiquidFeedback journal)
> Source: #🆔︱DID, LukaBloomRox, Oct 2022; #⬜︱macro-ideas, Feb 2025

---

## 9. Security Requirements

### SEC-001: ZK-SNARK Privacy
All privacy-sensitive operations MUST use zero-knowledge proofs (ZK-SNARKs from Verus's Zcash lineage) to prove assertions without revealing underlying data.
> Source: #Verus; Working Session 33 (Jan 2023)

### SEC-002: Sock Puppet Prevention
The system MUST implement robust Sybil resistance to prevent creation of fake identities. Multi-layered approach: KYC tiers + Verus identity uniqueness at L1 consensus.
> Source: Working Session 2 (Jun 2022); WS38 (Feb 2023)

### SEC-003: Voter Coercion Mitigation
The system SHOULD implement coercion resistance mechanisms (e.g., TrueVote-style decoy ballots, re-voting within window).
> Source: #⬜︱macro-ideas, LukaBloomRox, Feb 2025

### SEC-004: Credential Theft Protection
The system MUST protect against credential theft through:
- Delegation grace periods for rebuttals
- Multisig identity recovery (Verus native)
- Liveness attestation requirements
> Source: #📝︱working-session-notes, May 2024; WS36

### SEC-005: De-anonymization Resistance
The system MUST resist metadata-based de-anonymization attacks.
> Source: #⬜︱macro-ideas, LukaBloomRox, Feb 2025

### SEC-006: Stress Testing
The system MUST be stress-tested using:
- DDOS attack simulation tools
- Chaos engineering (Netflix Simian Army patterns)
- SmallBank and TPC-C database benchmarks
> Source: #StressTesting, Jan 2023

---

## 10. Legal & Compliance Requirements

### LEG-001: Non-Seditious Framing
All documentation and public communications MUST explicitly frame the platform as a civic engagement tool operating alongside existing government, not as a replacement or rival.
> Source: Working Sessions 5-6 (Jun-Jul 2022); gregoryarago critique, May 2024

### LEG-002: Securities Compliance
Token/funding models MUST be evaluated against securities regulations to avoid the LBRY vs SEC precedent of tokens classified as unregistered securities.
> Source: #💼︱legal-and-tax, StinkyPinky, Jun 2022; #🌐︱other-orgs, Nov 2022

### LEG-003: Privacy Legislation
The system MUST comply with applicable privacy legislation (PIPEDA, provincial privacy acts). ZK proofs provide a natural compliance mechanism.
> Source: Implied from identity requirements

### LEG-004: Content Moderation Policy (TBD)
The system needs a clear policy on content moderation vs censorship resistance. At no point should data be completely hidden, but classification and restriction mechanisms are needed.
> **Open Question:** Legal liability for hosting hateful content on a decentralized platform?
> Source: #Verus, LukaBloomRox, Feb 2023

### LEG-005: DAO Legal Entity Structure
The project MUST establish a legal entity structure that:
- Adopts **"code deference"** bylaws recognizing on-chain actions as valid corporate actions (Firm Protocol model, SSRN)
- Complies with Canadian corporate law while preserving decentralized governance
- Addresses DAO personhood risks demonstrated by the **CFTC Ooki DAO ruling** (enforcement against DAO as entity)
- References **Wyoming DAO Act** structures where applicable, while noting jurisdictional limitations for a Canadian entity
- Budgets for trademark registration (estimated $3,500 + $750 logo)
> Source: StinkyPinky (Andres Dovale), #💼︱legal-and-tax, Jul 2023; LexDAO engagement, Jun 2023; Ooki DAO ruling analysis, Jun 2023

### LEG-006: Electoral Law Compliance
The system MUST be designed to operate alongside (not in violation of) the Canada Elections Act and provincial electoral legislation. Shadow voting features MUST be explicitly framed as advisory/polling until formal legislative adoption.
> Source: gregoryarago critique, May 2024; Shadow Initiative debate, #💬︱general-chat, 2024-2025

### LEG-007: Government Credential Integration Pathway
The system SHOULD support integration with government-issued digital credentials (federal User-Centric Verifiable Digital Credentials initiative — github.com/canada-ca/ucvdcc, BC Wallet, Ontario Digital ID). If government cooperation is not forthcoming, the system MUST provide a credible KYC-partner fallback pathway for identity verification.
> Source: LukaBloomRox government outreach, #💬︱general-chat, Feb 2024; BC Wallet / DIACC POC report, #🍁︱british-colombia, Feb 2024

---

## 11. Funding & Sustainability Requirements

### FND-001: Free for End Users
The platform MUST be free for all citizen users. No subscription, no per-vote fees.
> Source: Working Session 42 (Mar 2023); #💬︱general-chat, May 2024

### FND-002: Charity:Water Model
Administrative and infrastructure costs MUST be funded through channels separate from user-facing operations, following the charity:water pattern.
> Source: Working Session 42 (Mar 2023)

### FND-003: Voting Chain Treasury Allocation
All LiquidVote-launched PBaaS voting chains MUST define a transparent treasury allocation in their chain launch parameters (e.g., 80% voter-stakers / 15% operating fund / 5% content creators). This allocation MUST be immutable after chain launch and publicly auditable by any participant before they stake or vote.
> **Status:** Designed — see 04-PROTO_DESIGN.md §8.6. The treasury allocation model follows established precedent (Zcash, Dash, Decred). This replaces the earlier "trickle up liquid delegation chains" concept with a cleaner, protocol-level mechanism.
> Source: #💬﹏﹏general-chat, LukaBloomRox, Aug 2025; Verus community research, Mar 2026; Node economics analysis

### FND-004: Dedicated Mining Pool
LiquidVote SHOULD operate a Verus mining pool for dedicated devices (CellHasher rigs, SBCs, old desktops). Mining rewards MUST be split transparently (e.g., 70% device owner / 20% operating fund / 10% content creators). **Critical constraint:** Verus's VerusHash 2.2 algorithm saturates all CPU cores during mining, making the device unusable for other tasks. Mining is only feasible on dedicated idle devices — not concurrently with normal app use.
> Source: #💬﹏﹏general-chat, LukaBloomRox, Aug 2025; Verus CellHasher community documentation

### FND-005: Private Governance-as-a-Service (GaaS)
Revenue SHOULD be generated by offering private organizations (political parties, unions, cooperatives, professional associations, corporate boards, NGOs) managed LiquidVote deployments on their own dedicated PBaaS chains. Pricing MUST be tiered by organization size: Community (< 1K members, $5K–15K/yr), Professional (1K–10K, $25K–75K/yr), Enterprise (10K–100K, $75K–250K/yr), National (100K+, $250K–1M/yr), plus per-event fees. GaaS revenue cross-subsidizes free public governance.
> **Status:** Designed — see 04-PROTO_DESIGN.md §8.10 for architecture and pricing tiers.
> Source: Blain Cellars, #💬︱general-chat, Aug 2025; #🏦︱treasury, Monkins, Jan 2023; Community deliberations on private org usage

### FND-006: Five-Stream Revenue Model
The platform MUST NOT depend on a single revenue source. The funding model SHOULD include at least: (1) voting chain treasury allocations, (2) CanaDAO chain staking revenue, (3) dedicated mining pool, (4) Private Governance-as-a-Service, and (5) grants/community funding. See 04-PROTO_DESIGN.md §8.7 for the quantified model.
> Source: Node economics analysis, 2026

### FND-007: Voter Gas Bootstrap
The system MUST automatically fund voter staking on public governance chains without requiring voters to hold, buy, or manage cryptocurrency. A Voter Gas Faucet operated by the platform MUST distribute micro-grants (~0.01 native units per voter) from the operating fund when verified voters connect to a voting chain. The app MUST auto-stake these grants and handle all transaction signing invisibly. The voter MUST NOT see any blockchain or cryptocurrency interface.
> **Status:** Designed — see 04-PROTO_DESIGN.md §8.9 for the self-funding loop and cost analysis.
> Source: #💬︱general-chat, LukaBloomRox, Jun 2023 (self-funding model); #🏦︱treasury, Monkins, Jan 2023 (chain economics)

### FND-008: Public/Private Chain Separation
Private organizational governance chains MUST be completely separate PBaaS instances from public governance chains. Private chain traffic MUST NOT consume any capacity, bandwidth, or compute resources from public governance chains at any level of government. This isolation MUST be enforced by the PBaaS architecture (separate chains with separate miners and stakers), not merely by software policy.
> **Status:** Designed — see 04-PROTO_DESIGN.md §8.10.1 for architecture.
> Source: Community deliberations, Mar 2026

### FND-009: Multi-Level Governance Cost Modelling
The funding model MUST account for chain launch costs across all three governance levels — federal (338 ridings), provincial (~717 ridings across 13 provinces/territories), and municipal (~3,500 municipalities). Revenue and cost projections MUST NOT be limited to federal referendum events alone. The VRSC-denominated chain decision (whether voting chains use VRSC directly as currency) MUST be resolved as a P0 dependency because it determines whether chain launches are net-positive or net-cost.
> **Status:** Designed — three structural innovations (three-tier voting, participation-scaled chains, GaaS-Government) close the gap. See 04-PROTO_DESIGN.md §8.11 for revised scenario analysis. VRSC-denominated chain decision remains open (TBD #31) but is no longer a blocker — model is viable without it.
> Source: Financial model review, Mar 2026

### FND-010: Shadow Parliament Significance Threshold
The system MUST define a significance threshold (quorum or support level) that determines when a Shadow Parliament deliberation triggers an ephemeral on-chain voting chain. Per-issue chain launches for all ~11,200 government actions/year across three levels are economically infeasible (112M VRSC at full rate). The threshold SHOULD leverage LiquidFeedback's existing quorum mechanisms. The tradeoff between democratic access and economic feasibility MUST be explicitly documented.
> **Status:** Designed — three-tier voting architecture (§8.11.1) resolves this. Tier 3 escalation requires ≥5% of eligible riding population to have participated in Tier 2 deliberation AND ≥2/3 supermajority votes to escalate. At ~5% trigger rate, 560 chain launches/year — manageable. Exact threshold tunable per jurisdiction.
> Source: Financial model review, Mar 2026

### FND-011: Three-Tier Voting Architecture
The system MUST implement three tiers of democratic engagement, all committed to chain: (1) Tier 1 lightweight deliberations (shared persistent PBaaS chain, multi-tenant, transaction fees only), (2) Tier 2 weighted deliberations (dedicated persistent PBaaS chain per jurisdiction, LiquidFeedback tallied, 10,000 VRSC one-time launch), and (3) Tier 3 formal referendums (ephemeral PBaaS chain with ZK secret ballot, 10,000 VRSC per chain). Only Tier 3 events incur per-event chain launch costs. Escalation from Tier 2 to Tier 3 MUST require crossing a configurable significance threshold. Chain-sharing heuristics MUST determine when a client outgrows a shared chain and needs a dedicated one (see §8.11.1 H1–H5).
> **Status:** Designed — see 04-PROTO_DESIGN.md §8.11.1.
> Source: Scalable governance economics brainstorm, Mar 2026

### FND-012: Participation-Scaled Chain Sizing
The system MUST scale the number of ephemeral voting chains to expected participation, not worst-case national capacity. The 339-chain riding-sharded model MUST remain the default for national referendums/elections (30M+ eligible voters). Non-national events (Shadow Parliament votes, provincial referendums, municipal votes) MUST use a participation-scaled formula: chains_needed = max(1, ceil(expected_voters ÷ voters_per_chain)). Tally chains are required only when N>1 chains are launched.
> **Status:** Designed — see 04-PROTO_DESIGN.md §8.11.2.
> Source: Scalable governance economics brainstorm, Mar 2026

### FND-013: GaaS-Government Revenue Stream
The platform MUST support municipalities and provinces as GaaS customers with the same architectural isolation and product capabilities as GaaS-Private (FND-008). Government GaaS clients MUST NOT have any influence on platform governance, access to other jurisdictions' data, or ability to impose conditions on the platform. The pricing model MUST be tiered by municipality population. Government-as-customer is explicitly distinguished from government-as-funder.
> **Status:** Designed — see 04-PROTO_DESIGN.md §8.11.3 and §8.10.2.
> Source: Scalable governance economics brainstorm, Mar 2026

---

## 12. User Experience Requirements

### UX-001: Dynamic Real-Time Updates
The interface MUST support dynamic real-time vote progress updates without page reloads (Angular/SPA architecture).
> Source: #⌨︱software-dev, Nov 2022

### UX-002: Interest-Based Feed
Users SHOULD see a personalized feed of issues based on their interests, qualifications, and geographic location.
> Source: #📝︱working-session-notes, LukaBloomRox, Jun 2023

### UX-003: Gamified Learning ("Level Up")
The system SHOULD implement a progressive learning system where:
- Users start with simple issues
- Completing courses/quizzes unlocks more complex topics
- "Greyed out" issues one level away provide learning motivation
- Badges on identity record qualifications
> Source: #📝︱working-session-notes, LukaBloomRox, Jun 2023

### UX-004: Visualization
The system SHOULD support visualization tools including chord diagrams for consensus visualization.
> Source: #💬︱general-chat, Blain Cellars, Dec 2022

### UX-005: AI Training Videos
The system MAY integrate AI-generated political training videos (Synthesia/HeyGen) distributed via CDN to help users "level up" for progressively complex issues.
> Source: #🌐︱other-orgs, LukaBloomRox, Dec 2023

---

## 13. Open Questions & TBDs

| # | Question | Relevant Req | Status |
|---|----------|-------------|--------|
| 1 | Transitive delegation vote counting: does C get 3 votes or 2 in A→B→C? | DEL-003 | Unresolved |
| 2 | Does fractional delegation undermine one-person-one-vote? | DEL-002 | Debated, needs formal analysis |
| 3 | Legal liability for hosting unmoderated content on decentralized platform? | LEG-004 | Unresolved |
| 4 | Cost implications of private voting on Verus? | VOT-002, INF-001 | Unknown |
| 5 | What data is stored as Verus chain primitives vs chain-backed PostgreSQL? | INF-003 | Resolved: all data on-chain; boundary is between native chain primitives and chain-backed PG (see §7.0) |
| 6 | ZK proofs vs Nil Compute Message for identity? | ID-003 | Under investigation |
| 7 | Which distributed PostgreSQL partner? | INF-003 | MangrovesDB went dark; German university TBD |
| 8 | Formal sedition/legal opinion needed | LEG-001 | Never obtained |
| 9 | AI agent delegation — should humans delegate votes to AI? | GOV-001 | Discussed but extremely early |
| 10 | Incentive model for citizen participation | GOV-007 | Core challenge, no definitive answer |
| 11 | Government credential pathway — all 3 levels unresponsive | ID-011, LEG-007 | Ongoing outreach; KYC fallback planned |
| 12 | Is CanaDAO/LiquidVote itself a DAO? | LEG-005 | Philosophical, unresolved |
| 13 | Is supplementary media CDN (IPFS/Arweave) needed beyond the distributed DB? | INF-009 | Distributed DB handles structured content; binary media TBD |
| 14 | DAO legal entity structure — code deference bylaws? | LEG-005 | StinkyPinky/LexDAO advising |
| 15 | Shadow voting vs polling — electoral law boundary? | LEG-006 | Advisory framing adopted, formal opinion needed |

---

*This requirements document was distilled from 3,301 Discord messages, 50 PDF meeting minutes, and 42+ working session records. All requirements are traceable to their source discussions. Requirements marked TBD require further community deliberation before implementation.*

---

## Version History

| Version | Date | Author | Summary of Changes |
|---------|------|--------|--------------------|
| 1.0 | 2026-03-16 | Myles Dear | Initial requirements: 13 functional requirement groups (FND-001–FND-013), non-functional requirements, accessibility, legal, and open questions. Incorporates all-on-chain principle, three-tier voting, participation-scaled chains, GaaS-Government (municipalities only), PII device-local storage (ID-013), 100-year horizon. |
