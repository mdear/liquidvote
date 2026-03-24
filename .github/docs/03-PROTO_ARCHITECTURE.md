# LiquidVote Proto-Architecture Document

> **Document Status:** PROTO — Based on the latest architectural consensus from Discord deliberations. Subject to significant revision as the project enters formal design phase.
>
> **Purpose:** Capture the current architectural vision for LiquidVote — the layer built on top of LiquidFeedback to enable nationwide liquid democracy on decentralized infrastructure.

---

## Table of Contents

1. [Architecture Overview](#1-architecture-overview)
2. [System Context Diagram](#2-system-context-diagram)
3. [Layer Architecture](#3-layer-architecture)
4. [Identity Architecture](#4-identity-architecture)
5. [Deliberation & Voting Architecture](#5-deliberation--voting-architecture)
6. [Data Architecture](#6-data-architecture)
7. [Infrastructure Architecture](#7-infrastructure-architecture)
8. [Integration Architecture](#8-integration-architecture)
9. [Security Architecture](#9-security-architecture)
10. [Deployment Architecture](#10-deployment-architecture)
11. [Architectural Decisions Record (ADR)](#11-architectural-decisions-record-adr)
12. [TBDs and Open Architectural Questions](#12-tbds-and-open-architectural-questions)

---

## 1. Architecture Overview

LiquidVote is a **decentralized liquid democracy platform** that extends LiquidFeedback with:
- Blockchain-backed identity and vote integrity (Verus)
- Secret ballot capability via ZK proofs
- Hierarchical geographic/jurisdictional scoping
- Gamified civic education
- Accessibility for non-technical users

### High-Level Architecture Principles

| Principle | Description | Source |
|-----------|-------------|--------|
| **Decentralized-first** | No single point of failure or control | MSN-003 |
| **FOSS** | All code free and open source | INF-006 |
| **Nation-agnostic core** | Canada is a plugin, not hardcoded | MSN-004 |
| **Privacy by default** | ZK proofs for all identity assertions | ID-003 |
| **No backdoors** | Zero master keys, skeleton keys, or override capabilities | ID-004 |
| **Censorship resistant** | Home-hosted nodes, blockchain consensus | INF-007 |
| **Build on proven foundations** | LiquidFeedback for deliberation, Verus for blockchain | INF-001, DLB-001 |

---

## 2. System Context Diagram

```
                                    ┌──────────────────────┐
                                    │   Government Bills    │
                                    │   (Federal/Prov/Mun)  │
                                    └──────────┬───────────┘
                                               │ Shadow Parliament Feed
                                               ▼
┌──────────────┐    ┌─────────────────────────────────────────────────┐
│   Citizens   │◄──►│              LiquidVote Platform                │
│  (Browsers/  │    │                                                 │
│   Mobile)    │    │  ┌──────────┐  ┌──────────┐  ┌──────────────┐  │
└──────────────┘    │  │Delibera- │  │  Polling  │  │Liquid Demo-  │  │
                    │  │  tion    │  │           │  │  cracy Vote  │  │
┌──────────────┐    │  └────┬─────┘  └─────┬────┘  └──────┬───────┘  │
│  KYC Partner │◄──►│       │              │               │          │
│ (valu.earth) │    │  ┌────┴──────────────┴───────────────┴──────┐  │
└──────────────┘    │  │         LiquidFeedback Core               │  │
                    │  │    (Schulze method, initiative model)      │  │
┌──────────────┐    │  └────────────────────┬─────────────────────┘  │
│ Professional │◄──►│                       │                        │
│ Credential   │    │  ┌────────────────────┴─────────────────────┐  │
│  Issuers     │    │  │     Distributed PostgreSQL Layer          │  │
└──────────────┘    │  │      (ChainifyDB-style WLC)               │  │
                    │  └────────────────────┬─────────────────────┘  │
┌──────────────┐    │                       │                        │
│   Verus      │◄──►│  ┌───────────────────┴──────────────────────┐ │
│  Blockchain  │    │  │   Verus Layer (Identity, ZK, Consensus)   │ │
│   Network    │    │  │   PBaaS Fractal Chains + Bridge           │ │
└──────────────┘    │  └──────────────────────────────────────────┘ │
                    └─────────────────────────────────────────────────┘
                                               │
                    ┌──────────────────────────┼──────────────────────┐
                    │                          │                      │
               ┌────▼─────┐           ┌───────▼───────┐     ┌───────▼──────┐
               │ Ethereum │           │   Courseware   │     │  Decentralized│
               │  Bridge  │           │   CDN (Video)  │     │   Location   │
               └──────────┘           └───────────────┘     │   (FOAM)     │
                                                            └──────────────┘
```

---

## 3. Layer Architecture

### Layer 1: Blockchain (Verus)
**Technology:** Verus (VerusCoin / VRSC)
**Purpose:** Identity consensus, vote integrity, cross-chain bridge, token economics
**Key capabilities:**
- L1 identity (VerusID) at consensus level
- PBaaS — create ephemeral voting sub-chains
- ZK-SNARK transactions (Zcash lineage)
- 50% PoW / 50% PoS ("Proof of Power")
- Quantum resistance (Falcon-512)
- Decentralized bridge to Ethereum
- Atomic cross-chain conversions

**Integration point:** `verus-typescript-primitives` library (Attestation.ts, MMR.ts)
> Source: #⌨︱software-dev, 2023-10-30

### Layer 2: Distributed Database
**Technology:** PostgreSQL with ChainifyDB-style WLC consensus (partner TBD)
**Purpose:** Store LiquidFeedback's complex relational schema in a distributed, tamper-evident manner
**Key design decisions:**
- Unmodified PostgreSQL core (no 4,000-line patches like IBM approach)
- Whatever-LedgerConsensus (WLC) — consensus on effects, not actions
- SQL-99 triggers for consensus enforcement
- Write-once-read-many semantics (DELETE/UPDATE excluded from consensus)
- "Any-2" consensus policy (any 2 of N nodes must agree)
- Recovery mechanism with 6-class landscape (state/action accessibility)
> Source: #Database on the Blockchain, Jan 2023

### Layer 3: Application Core (LiquidFeedback)
**Technology:** LiquidFeedback (forked/extended)
**Purpose:** Deliberation engine, initiative model, Schulze voting algorithm
**Key components to retain:**
- Issue-sorting algorithms for minority voice protection
- Phased deliberation model (discussion → verification → voting → result)
- Initiative maturity process
- Schulze beatpath ranked-choice counting
- Democratic revision control ("GitHub mode")

**Components to replace/extend:**
- Authentication → VerusID + ZK proofs
- Open-only ballot → add secret ballot via ZK
- PostgreSQL backend → distributed PostgreSQL
- Geographic scoping → jurisdiction-aware containers

### Layer 4: Application Extensions (LiquidVote Value-Add)
**Purpose:** Features unique to LiquidVote not in base LiquidFeedback
- **Gamified learning system** — progressive qualification, course tree, badges
- **Shadow Parliament feed** — automatic federation of government bills
- **Geofenced issue presentation** — FOAM-based jurisdiction awareness
- **Multi-tier KYC** — from insipid to government-level identity
- **AI training video pipeline** — Synthesia/HeyGen courseware
- **Credential cookie system** — W3C Verifiable Credentials

### Layer 5: Presentation
**Technology:** Angular/TypeScript + Cordova (mobile)
**Purpose:** User-facing interface
**Key requirements:**
- Real-time dynamic updates (SPA, no page reloads)
- WCAG 2.1 accessibility
- Interest-based personalized feed
- Chord diagram consensus visualization
- The Graph for GraphQL on-chain data indexing

---

## 4. Identity Architecture

### VerusID Hierarchy

```
LiquidVote@                          (root identity)
├── voter1.LiquidVote@               (citizen identity)
├── voter2.LiquidVote@               (citizen identity)
├── LiquidVote.Ontario@              (provincial sub-space)
│   ├── voter3.LiquidVote.Ontario@
│   └── LiquidVote.Ontario.Ottawa@   (municipal sub-space)
│       └── voter4.LiquidVote.Ontario.Ottawa@
├── LiquidVote.Alberta@
│   └── LiquidVote.Alberta.Calgary@
└── ...
```

### Identity Flow

```
┌──────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│  New User │───►│ Insipid KYC  │───►│ Community    │───►│ Government   │
│           │    │ (email/basic)│    │ KYC (badges) │    │ KYC (full)   │
└──────────┘    └──────┬───────┘    └──────┬───────┘    └──────┬───────┘
                       │                   │                    │
                       ▼                   ▼                    ▼
                 ┌───────────┐      ┌───────────┐       ┌───────────┐
                 │ Can: poll │      │ Can: poll  │       │ Can: poll  │
                 │           │      │ + deliber- │       │ + deliber- │
                 │           │      │   ate      │       │ + binding  │
                 │           │      │            │       │   vote     │
                 └───────────┘      └───────────┘       └───────────┘
```

### Credential/Badge Architecture

```
┌────────────────────────────────────────────────┐
│                VerusID: voter1                  │
│                                                │
│  ┌─────────────────────────────────────────┐   │
│  │ PUBLIC CREDENTIALS                      │   │
│  │  • LiquidVote Member badge              │   │
│  │  • Environmental Qualification L3       │   │
│  │  • Ottawa Municipal Voter               │   │
│  └─────────────────────────────────────────┘   │
│                                                │
│  ┌─────────────────────────────────────────┐   │
│  │ PRIVATE CREDENTIALS (ZK-provable)       │   │
│  │  • Government ID → "Is Canadian Citizen"│   │
│  │  • Age → "Is over 18"                  │   │
│  │  • Address → "Lives in Ontario"         │   │
│  └─────────────────────────────────────────┘   │
│                                                │
│  ┌─────────────────────────────────────────┐   │
│  │ DELEGATION COOKIES                      │   │
│  │  • Environmental → delegate_A.LV@       │   │
│  │  • Education → delegate_B.LV@           │   │
│  │  • Finance → (self / direct vote)       │   │
│  └─────────────────────────────────────────┘   │
│                                                │
│  ┌─────────────────────────────────────────┐   │
│  │ LIVENESS                                │   │
│  │  • Status: ALIVE                        │   │
│  │  • Last attestation: 2026-01-15         │   │
│  │  • Death authority: OntarioCoroner.LV@  │   │
│  └─────────────────────────────────────────┘   │
└────────────────────────────────────────────────┘
```

---

## 5. Deliberation & Voting Architecture

### Voting Event Lifecycle

```
Phase 1: ISSUE CREATION
   │  Creator defines issue + prerequisites + jurisdiction
   │  System creates or selects a Verus sub-chain for this voting event
   │
Phase 2: DISCUSSION (configurable duration, default: variable)
   │  Participants discuss, propose competing initiatives
   │  LiquidFeedback initiative model applies
   │  Minority voice algorithms ensure diversity
   │
Phase 3: VERIFICATION (configurable)
   │  Initiatives freeze; supporter counts verified
   │  Qualification quizzes administered
   │  Delegation power calculated
   │
Phase 4: VOTING (default: 1 week)
   │  Secret ballot: voter submits ZK proof of:
   │    (a) valid identity  (b) jurisdictional eligibility
   │    (c) qualification prerequisites met
   │  Vote recorded on Verus sub-chain
   │  Open ballot: identity visible with vote
   │
Phase 5: RESULT
   │  Schulze beatpath method calculates winner
   │  Results published to multiple channels
   │  32-byte proof point archived to main chain
   │  Sub-chain data archived to database
   │  Sub-chain abandoned
```

### Ephemeral Voting Chain Pattern (from Mike Toutonghi meeting)

**Single-chain pattern** (municipal/provincial votes):

```
Main Verus Chain ─────────────────────────────────────────────────►
       │                                           ▲
       │  launch sub-chain                         │ archive proof point (32 bytes)
       ▼                                           │
    ┌──────────────────────────────────────────────────┐
    │  Voting Sub-Chain (ephemeral)                    │
    │                                                  │
    │  Voters secure chain through staking             │
    │  Votes recorded as ZK transactions               │
    │  Result computed by Schulze algorithm             │
    │                                                  │
    │  On completion: all data → database              │
    │                 proof point → main chain          │
    │                 sub-chain → abandoned             │
    └──────────────────────────────────────────────────┘
```

**Multi-chain pattern** (national referendums — see 04-PROTO_DESIGN.md §4.5):

```
LiquidVote Chain ──────────────────────────────────────────────────────────────────►
       │                                                           ▲
       │  launch 339 chains                                        │ notarize
       ▼                                                           │
    ┌─────────────────────────────────────────────────────────────────────┐
    │  Tally Chain (FedRef-2027-Tally)                                    │
    │                                                                     │
    │  ┌──────────────┐ ┌──────────────┐       ┌──────────────┐          │
    │  │ Riding-001   │ │ Riding-002   │  ...  │ Riding-338   │          │
    │  │ ~80K voters  │ │ ~75K voters  │       │ ~25K voters  │          │
    │  │ ZK ballots   │ │ ZK ballots   │       │ ZK ballots   │          │
    │  │ local result ─┼──────────────────────►│ local result ─┼──►      │
    │  └──────────────┘ └──────────────┘       └──────────────┘  │       │
    │                                                             │       │
    │  338 results collected → matrices summed → national result  │       │
    │  All chains archived → proof point → LiquidVote → Verus main  │       │
    └─────────────────────────────────────────────────────────────────────┘
```

### PBaaS Fractal Chain Architecture — Deep Dive

#### Concept: Autochains (from Verus Vision Paper, 2018)

PBaaS chains — originally termed "autochains" in the Verus Vision Paper — are **automatically instantiated, fully independent blockchains** that run in parallel to the main Verus chain. Each autochain:

- Inherits all Verus protocol capabilities (identity, ZK-SNARKs, DeFi, consensus)
- Operates with its own dedicated bandwidth (no congestion coupling to main chain or sibling chains)
- Is secured by its own population of stakers + merge-mined by up to 22 Verus PoW miners simultaneously
- Is periodically **notarized** back to its parent chain by the decentralized miner/staker network
- Can be **transient** (launched, used, abandoned) or **persistent** (long-running)

> *"Autochains are exactly what they sound like — automatically instantiated blockchains."*
> — Verus Vision Paper, §3.1

#### Launching a PBaaS Chain

A PBaaS chain is launched via a protocol-level transaction (no smart contracts, no coding):

```
LAUNCH PARAMETERS:
  name:             "LiquidVote-FedRef-2027-C42"
  parent:           "LiquidVote"                     // parent chain
  launch_cost:      10,000 VRSC                   // split: 5,000 to parent miners, 5,000 to new chain miners
  consensus:        VerusPoP (50% PoW / 50% PoS)  // inherited from parent
  block_time:       60 seconds (configurable)
  end_block:        20,160 (≈ 14 days)            // optional: finite-life chain
  native_currency:  auto-created                   // voters earn staking rewards
  notarization:     to parent ("LiquidVote")          // proof points flow upward
  capabilities:     ZK-SNARKs, VerusID, DeFi      // inherited from Verus L1
```

> Source: Mike Toutonghi meeting notes, #Verus channel, April 2023; Verus Vision Paper, §3.1

#### Notarization and Proof Points

Notarizations are the cryptographic backbone of cross-chain trust:

```
PBaaS Voting Chain (running)
  │
  │ Every N blocks, Verus miners/stakers create a NOTARIZATION:
  │   {
  │     chain_id:        "LiquidVote-FedRef-2027-C42",
  │     block_height:    12,500,
  │     state_root:      0xabcdef...  (Merkle root of entire chain state),
  │     proof:           32 bytes (compact cryptographic commitment)
  │   }
  │
  └──► Notarization posted to parent chain ("LiquidVote")
         │
         └──► LiquidVote notarized to main Verus chain
                │
                └──► (Optional) Verus notarized to Ethereum via bridge
```

**Key properties of notarizations:**
- A single 32-byte notarization can **prove anything** on the blockchain behind it
- After a voting chain is abandoned, the notarization + archived database = permanently provable record
- Data can be replicated a trillion times; without the proof point, it is unverifiable — with it, every copy is provable
- Notarizations flow **upward** through the fractal hierarchy: voting chain → LiquidVote chain → Verus main chain

> *"Use same kind as proof points, notarizations, with single notarization can prove anything on blockchain behind that notarization."*
> — Mike Toutonghi, CanaDAO Discord, April 2023

#### Fractal Jurisdiction Mapping

PBaaS chains map directly to LiquidVote's geographic/jurisdictional hierarchy:

```
Verus Main Chain (global root)
  │
  ├── LiquidVote Chain (persistent — national identity, governance, DeFi)
  │     │
  │     ├── Federal Referendum Tally Chain (transient — aggregates 338 riding results)
  │     │     ├── Riding-001 Chain (transient — ~80K voters, ZK ballots, local result)
  │     │     ├── Riding-002 Chain (transient — ~75K voters)
  │     │     ├── ... (338 riding chains total)
  │     │     ├── Riding-338 Chain (transient — ~25K voters)
  │     │     └── Tally aggregates all riding results → notarize → LiquidVote → Verus
  │     │
  │     ├── Ontario Chain (semi-persistent — provincial governance)
  │     │     ├── Toronto Municipal Chain (transient — per vote)
  │     │     ├── Ottawa Municipal Chain (transient)
  │     │     └── Notarization → LiquidVote → Verus
  │     │
  │     ├── BC Chain (semi-persistent)
  │     │     ├── Vancouver Municipal Chain (transient)
  │     │     └── Notarization → LiquidVote → Verus
  │     │
  │     └── [13 provinces/territories...]
  │
  ├── Ethereum Bridge (non-custodial, trustless via VIP)
  │     └── ERC-20/ERC-721/ERC-1155 interoperability
  │
  └── [Other PBaaS chains — other nations, organizations, etc.]
```

**Scaling arithmetic (multi-chain referendum):**
- 1 PBaaS chain: 75–800 TPS (depending on block time and configuration)
- 338 federal ridings × 1 chain each + 1 tally chain = 339 parallel chains during a national referendum
- Each riding: ~100K voters → trivially handled by a single chain (100K ballots at 75 TPS = 22 minutes)
- Total aggregate capacity: 25,350–270,400 TPS — massive surplus for 30M voters
- Each riding's voters stake and secure their own chain — decentralized by design
- Results roll up: riding chains → tally chain → LiquidVote → Verus main chain
- For Schulze ranked-choice: pairwise preference matrices are additively decomposed per riding, summed on the tally chain (see 04-PROTO_DESIGN.md §4.5.4)

#### Security Isolation

Each PBaaS chain is **security-isolated** from all others:

| Property | Description |
|----------|-------------|
| **Bandwidth isolation** | Congestion on one chain cannot affect another |
| **Validator isolation** | Each chain has its own PoS staker set (the voters themselves) |
| **Merge-mining** | Up to 22 PBaaS chains can be merge-mined by each PoW miner, without splitting hash power |
| **Attack isolation** | Compromising one voting chain does not affect any other chain |
| **PoW + PoS hybrid** | 50% of blocks solved by CPU mining (ASIC-resistant VerusHash), 50% by staking (no minimum balance) |
| **Notarization anchor** | Even if a chain is attacked, the notarizations on the parent chain provide an immutable audit trail |

> *"Each poll is conducted on its own, automatically-created-and-validated blockchain, operating under its own visible validation rules."*
> — Verus Vision Paper, §3.3

#### Data Boundary: Native Chain vs Chain-Backed PostgreSQL (from LukaBloomRox)

> *"Ultimately we need to figure out what information belongs on the native LiquidVote (or fractal derivative) blockchain natively, and what information belongs on a DB overlay also on-chain. All data is on-chain — the question is which Verus mechanism stores it."*
> — LukaBloomRox, #Verus channel, April 2023 (updated Mar 2026: off-chain storage eliminated from design)

| Data Type | Location | Rationale |
|-----------|----------|-----------|
| Vote ballots (ZK-encrypted) | Voting sub-chain (Verus native) | Immutable, provable, bandwidth-isolated |
| Vote results (Schulze output) | Voting sub-chain + chain-backed DB replica | Permanently queryable + provably correct |
| Voter eligibility proofs | Voting sub-chain (Verus native) | ZK-SNARKs verify without revealing identity |
| VerusID identity data | Main Verus chain / LiquidVote chain (Verus native) | Persistent, consensus-level, key-rotatable |
| Deliberation threads | Chain-backed distributed PostgreSQL | High-volume text; stored on persistent PBaaS chains via distributed PG storage layer |
| Learning records / badges | On-chain (VerusID attestations) | Portable, verifiable credentials |
| Delegation graphs | Verus chain (authoritative) + chain-backed PG (queryable replica) | Queryable for visualization + tamper-evident |

#### Cross-Chain Bridge Architecture

Verus Internet Protocol (VIP) enables provable, decentralized cross-chain communication:

```
Verus Main Chain ◄────────────────────► Ethereum
       │            Trustless Bridge              │
       │   MMR proofs → ETH                       │
       │   PATRICIA Trie proofs → Verus           │
       │                                          │
       │   Bridged assets:                        │
       │     ETH, DAI, MKR, any ERC-20            │
       │     ERC-721 (NFTs), ERC-1155             │
       │     VRSC, VerusID sub-tokens             │
       │                                          │
       │   No custodian, no multisig committee    │
       │   Secured by miners + stakers only       │
       └──────────────────────────────────────────┘
```

The bridge operates through **cross-chain export transactions** (see Bridge channel, Jan 2023):
- Serialized JSON transaction objects containing currency values, destination chains, and recipient addresses
- Miners and stakers on both sides validate and relay proofs
- Fee-based incentive model: bridge operators earn fees for relaying, making the system self-sustaining

> Source: Monkins (Chris), #Bridge channel, Jan 2023; verus.io documentation

---

## 6. Data Architecture

### Data Classification

| Data Type | Storage | Mutability | Privacy |
|-----------|---------|-----------|---------|
| Identity (VerusID) | On-chain (L1) | Updatable (key rotation) | Public namespace, private credentials |
| Credentials/Badges | On-chain (L1) | Append-only (with revocation) | ZK-provable |
| Initiatives/Issues | Chain-backed distributed PostgreSQL | WORM (Write-Once-Read-Many) | Public |
| Discussions | Chain-backed distributed PostgreSQL | WORM | Public |
| Votes (secret) | Verus sub-chain → archived to DB | Immutable | ZK-anonymous |
| Votes (open) | Verus sub-chain → archived to DB | Immutable | Public |
| Results | Chain-backed distributed PostgreSQL + main chain proof | Immutable | Public |
| Courseware | Version-controlled (git-like via LF GitHub mode) | Versioned | Public |
| User preferences | Local device storage (encrypted) | Mutable | Private |
| PII (KYC docs, real name, contact info) | Local device storage (AES-256-GCM) | Mutable | Private — never transmitted |
| Private keys / seed phrase | Local device storage (AES-256-GCM + hardware key) | Immutable (rotate via VerusID) | Private — never transmitted |
| Encrypted backup (.lvbackup) | Local device (default) or user-chosen cloud (opt-in) | Versioned by user | Encrypted — opaque to cloud providers |

### Content Storage — Historical Evaluation (Superseded)

The project conducted a multi-month evaluation (May 2022–January 2024) of distributed storage protocols for large binary content. The early architectural assumption, articulated by **deeehm** (#🌐︱other-orgs, 2023-02-11), was: *"voting results on-chain, everything else off-chain."* This assumption has since been fully superseded.

The adoption of a **distributed database layer** (PostgreSQL + WLC consensus — see Layer 2) means all structured data is stored on-chain via chain-backed distributed PostgreSQL. The database itself uses Verus fractal blockchains as its storage layer, providing tamper-evidence, censorship-resistance, and long-term distributed archival for all deliberation content, courseware, and structured data.

The protocols evaluated below remain relevant only as **potential supplements** for large binary media (video courseware, scanned documents) that are poorly suited to relational databases. They are not a required architectural layer.

| Protocol | Type | Evaluation Notes |
|----------|------|------------------|
| **IPFS** (Protocol Labs) | Distributed hash table / pinning | Battle-tested; endorsed by RyanCoordinator; garbage-collected if not pinned (Filecoin mitigates) |
| **Arweave** | Permanent storage (permaweb) | 200-year archival model; sustainability questioned by Ryan; Monkins preferred it for VerusID bio data |
| **Jackal Protocol** | Decentralized storage (Cosmos) | Instant retrieval; different ecosystem (Cosmos, not Verus) |
| **Joystream** | Video CDN + DAO | 13 storage + 7 distribution nodes across 4 continents; CDN partnership explored |

**Current position:** The distributed database (Layer 2) handles all structured content. IPFS or Arweave MAY be used as a supplementary CDN for large binary media assets if needed, but this is an optimization, not a core architectural dependency.

### Database Schema Strategy

LiquidFeedback's existing PostgreSQL schema is the baseline. Extensions needed:

```
LiquidFeedback Core Schema (retained)
├── issue management tables
├── initiative management tables
├── suggestion/opinion tables
├── delegation tables
├── voting/ballot tables
└── member tables (→ extended for VerusID integration)

LiquidVote Extensions (new)
├── jurisdiction_hierarchy (geographic/political nesting)
├── credential_types (badge definitions, issuers)
├── qualification_courses (learning tree)
├── qualification_results (quiz completions)
├── verus_chain_registry (sub-chain ↔ issue mapping)
├── proof_points (32-byte chain anchors)
├── delegation_cookies (per-topic delegation records)
└── shadow_parliament_bills (federated government legislation)
```

---

## 7. Infrastructure Architecture

### Node Architecture

LiquidVote defines four classes of network participants (see 04-PROTO_DESIGN.md §8.1 for full taxonomy):

| Class | Role | Runs 24/7? | Mines? | Stakes? | Count Target (Production) |
|-------|------|-----------|--------|---------|--------------------------|
| **Infrastructure Node** | Full Verus + PostgreSQL + API + web | Yes | Yes (merge-mines ≤22 chains) | Yes | 200–1,000 |
| **Dedicated Miner** | VerusHash 2.2 PoW only | Yes | Yes (CPU-saturated) | No | 500–2,000 |
| **Voter Node** | Lightweight PoS on riding chain | During vote only | No | Yes (voters = stakers) | Millions per referendum |
| **Cloud Surge** | Temporary full node for peak events | During events only | Optional | Yes | 10–50 per referendum |

**Infrastructure Node** (the backbone — runs in a private home):

```
┌─────────────────────────────────────────────────────────┐
│                  LiquidVote Node                        │
│                (runs in private home)                   │
│                                                         │
│  ┌────────────────┐  ┌────────────────┐                │
│  │  Verus Miner   │  │  PostgreSQL    │                │
│  │  (verusd)      │  │  (w/ WLC       │                │
│  │                │  │   consensus)   │                │
│  │  • Mining      │  │                │                │
│  │  • Staking     │  │  • LF schema   │                │
│  │  • ZK proofs   │  │  • LV exts     │                │
│  │  • REST API    │  │  • Triggers    │                │
│  └───────┬────────┘  └───────┬────────┘                │
│          │                   │                          │
│  ┌───────┴───────────────────┴────────────────────┐    │
│  │        LiquidVote Application Server            │    │
│  │        (LiquidFeedback + LV extensions)         │    │
│  │                                                 │    │
│  │  • REST/GraphQL API                            │    │
│  │  • WebSocket for real-time updates             │    │
│  │  • The Graph indexer (on-chain data → GraphQL) │    │
│  └─────────────────────┬───────────────────────────┘    │
│                        │                                │
│  ┌─────────────────────┴───────────────────────────┐    │
│  │        Web Server (nginx/caddy)                 │    │
│  │        Angular SPA + Cordova mobile             │    │
│  └─────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

### Network Topology

```
  Home Node A ◄──────────► Home Node B
       ▲                        ▲
       │    Verus P2P Network   │
       ▼                        ▼
  Home Node C ◄──────────► Home Node D
       ▲                        ▲
       │                        │
       ▼                        ▼
  ┌─────────┐            ┌──────────────┐
  │ Ethereum│            │ Digital Ocean│
  │ Bridge  │            │ (surge only) │
  └─────────┘            └──────────────┘
```

### Surge Capacity for National Events

During nationwide referendums, temporary cloud nodes (Digital Ocean) spin up to handle load. After the event, data is archived and cloud resources released. This hybrid model ensures:
- Normal operation: home-hosted (censorship resistant)
- Peak demand: cloud-assisted (scalable)
> Source: #⌨︱software-dev, LukaBloomRox, May 2024

---

## 8. Integration Architecture

### External System Integrations

| System | Protocol | Purpose |
|--------|----------|---------|
| Ethereum | Verus Bridge (decentralized) | Cross-chain asset movement, DeFi |
| Government bill feeds | RSS/API scraping | Shadow Parliament bill federation |
| KYC partners (valu.earth) | API | Government-level identity verification |
| Professional credential issuers | W3C VC API | Badge/credential issuance |
| FOAM | API | Decentralized geolocation |
| The Graph | GraphQL | Index on-chain data for web frontend |
| Synthesia/HeyGen | API | AI training video generation |
| CDN (Joystream/traditional) | HTTP/IPFS | Training video distribution |

### API Architecture

```
External Clients
       │
       ▼
┌──────────────────────────────────┐
│    API Gateway (REST + GraphQL)  │
│    + WebSocket for real-time     │
├──────────────────────────────────┤
│                                  │
│  /api/v1/identity/               │  ← VerusID CRUD, credential queries
│  /api/v1/issues/                 │  ← Issue management, initiative CRUD
│  /api/v1/deliberation/           │  ← Discussion threads, suggestions
│  /api/v1/voting/                 │  ← Vote submission, result queries
│  /api/v1/delegation/             │  ← Delegation management, cookies
│  /api/v1/learning/               │  ← Courses, quizzes, progress
│  /api/v1/jurisdiction/           │  ← Geographic/political scoping
│  /api/v1/shadow-parliament/      │  ← Government bill feeds
│                                  │
│  /graphql                        │  ← The Graph indexed on-chain data
│  /ws                             │  ← Real-time vote progress, alerts
│                                  │
└──────────────────────────────────┘
```

---

## 9. Security Architecture

> **Whitepaper reference:** [WHITEPAPER.md §15 — Security & Resilience](WHITEPAPER.md#15-security--resilience)
> **Design reference:** [04-PROTO_DESIGN.md §10 — Security Design](04-PROTO_DESIGN.md#10-security-design)
> **Implementation reference:** [05-PROTO_IMPLEMENTATION.md §6 — Security Implementation](05-PROTO_IMPLEMENTATION.md#6-security-implementation)

### Threat Model (High-Level)

| Threat | Mitigation | Layer |
|--------|-----------|-------|
| Sock puppets / Sybil attack | Multi-tier KYC + Verus L1 identity uniqueness | Identity |
| Voter coercion | Secret ballot via ZK; decoy ballot option (TBD) | Voting |
| 51% attack | Verus hybrid PoW+PoS; crypto51 cost monitoring | Blockchain |
| State shutdown | Home-hosted nodes; no single cloud provider | Infrastructure |
| Credential theft | Delegation grace periods; multisig recovery | Identity |
| De-anonymization | ZK proofs; metadata minimization | Privacy |
| Database tampering | WLC consensus; write-once semantics; Merkle proofs | Data |
| Dead person voting | Liveness bit; coroner's office multisig | Identity |
| DDoS | Distributed architecture; node diversity | Infrastructure |
| History rewriting | WORM database; blockchain proof points | Data |

### Trust Model

```
                    ┌─────────────────┐
                    │   Root of Trust  │
                    │  Verus L1 Chain  │
                    │  (consensus)     │
                    └────────┬────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
    ┌─────────▼──────┐ ┌────▼──────┐ ┌─────▼───────┐
    │  LiquidVote@   │ │  KYC      │ │ Professional│
    │  (namespace    │ │  Partners │ │ Credential  │
    │   authority)   │ │  (badges) │ │ Issuers     │
    └────────────────┘ └───────────┘ └─────────────┘
```

---

## 10. Deployment Architecture

### Phase 1: Development/Testing
- Local Docker containers
- Verus testnet (VRSCTEST)
- Single PostgreSQL instance (no consensus layer)
- LiquidFeedback with VerusID integration prototype

### Phase 2: Alpha (Small Community)
- 3–5 home-hosted infrastructure nodes
- Verus PBaaS test chain
- LiquidFeedback with basic VerusID auth
- Single jurisdiction (e.g., one Calgary constituency)
- **No censorship resistance** — lab environment
- **Node operators:** core team members only

### Phase 3: Beta (Political Party Pilot)
- 10–20 infrastructure nodes (home-hosted + Blain Cellars VPS)
- 10–50 dedicated mining devices (CellHasher rigs, Orange Pi boards)
- Distributed PostgreSQL (when partner secured)
- Multi-jurisdiction support
- Courseware/learning system
- First GaaS pilot: political party on dedicated private chain
- **Minimal censorship resistance** — vulnerable to focused legal action

### Phase 4: Scale (Constituency → Provincial)
- **50–200 infrastructure nodes** across 8–10 provinces (see 04-PROTO_DESIGN.md §8.4)
- **100–500 dedicated mining devices** in LiquidVote mining pool
- 5–10 international nodes (outside Canadian jurisdiction)
- **≥100 active PoW miners** during referendum events (merge-mining in 22-chain bands)
- Voter nodes: thousands during voting periods (voters ARE the PoS stakers — see §8.3)
- Voter Gas Faucet operational: auto-funded staking for all public voters (see §8.9)
- GaaS: 3–5 private org clients on dedicated chains (see §8.10)
- Digital Ocean surge capacity for peak events
- Full ZK identity with government KYC
- Shadow Parliament with all three government levels
- Complete gamified learning system
- **Minimum viable censorship resistance** — politically impractical to seize simultaneously

### Phase 5: Production (Nationwide)
- **200–1,000 infrastructure nodes** across all 13 provinces/territories
- **500–2,000 dedicated mining devices** (growing mining pool)
- 20–50 international nodes
- National referendum capability: 339 parallel chains supported by 100+ merge-miners
- Voter PoS: up to millions of concurrent stakers during referendum
- **Strong censorship resistance** — no government has shut down a network of this scale

### Maturity (Year 3+)
- **1,000–5,000 infrastructure nodes** nationwide + international
- **2,000–10,000 mining devices**
- 100+ international nodes
- **Sovereign-grade censorship resistance** — comparable to mid-tier global cryptocurrency networks

---

## 11. Architectural Decisions Record (ADR)

### ADR-001: Verus over Ethereum/Radix for Blockchain Layer
**Decision:** Use Verus blockchain as the primary L1
**Context:** Evaluated Ethereum, Polygon, Radix DLT, BSV, ICP
**Rationale:** L1 identity at consensus level; fair launch; PBaaS fractal chains; native ZK-SNARKs; quantum resistance; no DPoS/oligarchy risk
**Consequences:** Smaller developer community; less tooling; requires Verus-specific expertise
> Source: WS33, Jan 2023; #⌨︱software-dev

### ADR-002: LiquidFeedback over Custom Voting Engine
**Decision:** Fork/extend LiquidFeedback rather than build from scratch
**Context:** Evaluated Aragon, Snapshot, Vocdoni, Represent.me, Decidim, Google Votes
**Rationale:** Most comprehensive open-source liquid democracy implementation; proven algorithms; minority voice protection; initiative model; 10+ years of development
**Consequences:** PostgreSQL dependency; Lua backend; must port/extend for blockchain integration
> Source: #🧠︱learn, Jul 2022; WS9-14

### ADR-003: Secret Ballot via ZK Proofs
**Decision:** Extend LiquidFeedback's open-only ballot model with ZK-proof-based secret ballots
**Context:** LiquidFeedback explicitly cannot scale to national level due to open-only ballots
**Rationale:** ZK proofs can verify voter eligibility without revealing identity, overcoming LiquidFeedback's fundamental limitation
**Consequences:** Increased computational cost; requires ZK circuit design; Verus's native ZK support helps
> Source: #🧐︱research, LukaBloomRox, Dec 2022

### ADR-004: ChainifyDB-Style Database Layer (not IBM/Credereum)
**Decision:** Use WLC consensus on unmodified PostgreSQL
**Context:** Evaluated IBM (too invasive), Credereum (centralized), BigchainDB (key-value only), AERGO (DPoS risk)
**Rationale:** ChainifyDB requires only SQL-99 triggers, supports heterogeneous DBMS, 6x better throughput than Fabric, has recovery mechanism
**Consequences:** Need to find/build the WLC layer; MangrovesDB was closest match but went dark
> Source: #Database on the Blockchain, Jan 2023

### ADR-005: Home-Hosted Nodes over Cloud
**Decision:** Primary hosting in private homes, cloud only for surge
**Context:** Government shutdown risk for cloud-hosted infrastructure
**Rationale:** "Much more difficult for a bad state actor to shut down 1,000 households rather than one cloud provider with 1,000 tenants." Quantified analysis (04-PROTO_DESIGN.md §8.4) shows: 10 nodes = trivially vulnerable; 50 nodes across 8 provinces = costly to attack; 200 nodes across 10 provinces + international = politically impractical; 1,000+ nodes = effectively unstoppable. No government has ever shut down a network with 1,000+ geographically distributed nodes.
**Consequences:** Requires user-friendly node installation; variable uptime; need UPS and dual-homed networking guidance; minimum 5–10 international nodes outside Canadian jurisdiction as permanent fallback
> Source: #⌨︱software-dev, LukaBloomRox, May 2024; Censorship resistance analysis (04-PROTO_DESIGN.md §8.4)

### ADR-006: Vocdoni Evaluated but Not Selected
**Decision:** Do not adopt Vocdoni; use LiquidFeedback for all deliberation tiers including lightweight polling
**Context:** Vocdoni validated as user-friendly with email whitelisting; proven at scale (FC Barcelona, Bellpuig municipal referendum, Omnium cultural association). Tested in Session 26 (November 2022).
**Rationale:** Although Vocdoni performed well in evaluation, maintaining two separate voting/deliberation systems introduces unnecessary integration complexity and UX confusion. LiquidFeedback's polling mode covers lightweight use cases, and the three-tier voting architecture (§8.11.1) handles cost scaling through shared/dedicated/ephemeral chains rather than a separate polling tool. All data must be on-chain via the chain-backed PostgreSQL layer — introducing a second voting backend would fragment the data model.
**Consequences:** Single deliberation engine simplifies integration, UX, and data governance. Vocdoni remains a reference for user-friendliness benchmarking.
> Source: WS26, Nov 2022; three-tier voting architecture revision, Mar 2026

### ADR-007: PBaaS Fractal Chains for Voting Scalability
**Decision:** Use Verus PBaaS (autochains) to launch dedicated, transient voting chains for each election/referendum, organized in a fractal hierarchy mirroring Canada's jurisdictional structure
**Context:** A nationwide voting system must handle 30M+ simultaneous voters without congestion. Single-chain solutions bottleneck at scale. L2 and sidechain approaches compromise decentralization.
**Rationale:**
- PBaaS chains are protocol-level primitives (no smart contracts, no coding required to launch)
- Each chain operates with independent bandwidth — no congestion coupling between elections
- Voters secure their own voting chain through staking, making them personal guardians of the election
- Transient chains can be launched for a voting period, archived, and abandoned — reducing permanent storage burden
- 32-byte notarizations permanently prove the integrity of abandoned chains
- Fractal nesting (federal → provincial → municipal) maps directly to jurisdictional requirements
- 75–800 TPS per chain × N parallel chains = virtually unlimited aggregate throughput
- Security isolation prevents attack on one election from affecting any other
- Merge-mining allows PoW miners to secure up to 22 chains simultaneously without splitting hash power
**Consequences:**
- 10,000 VRSC cost per chain launch (must be factored into operating budget)
- Requires chain lifecycle management tooling (launch, monitor, archive, abandon)
- Voters must run lightweight staking software during voting period (or delegate to trusted nodes)
- Archival strategy needed: which data to database vs. which to IPFS/DHT
**Key quotes:**
> *"Launch chain, do a voting over period of time. Use the database to archive results and analysis. Nationwide / worldwide process could be archived in an absolutely provable way, abandon blockchains."*
> — Mike Toutonghi via LukaBloomRox, #Verus channel, April 2023

> *"We like to think that — on a Verus autochain — a 51% attack is called winning a poll."*
> — Verus Vision Paper, 2018

> Source: Mike Toutonghi meeting, #Verus channel, April 2023; Verus Vision Paper §3.1, §3.3; verus.io PBaaS documentation

### ADR-008: Public/Private Chain Separation for GaaS
**Decision:** Private organizational governance (political parties, unions, cooperatives, corporations) runs on completely separate PBaaS chains from public governance, with guaranteed resource isolation
**Context:** The community determined early that private organizations should be able to use LiquidVote infrastructure, but raised the hard constraint that private use must NEVER take capacity from public governance at any level of government.
**Rationale:**
- PBaaS chains are fully independent blockchains — separate miners, stakers, bandwidth, and state
- Resource isolation is architectural, not policy-based: private chains physically cannot consume public chain resources
- Private GaaS revenue cross-subsidizes free public democracy (the cross-subsidy model)
- Each private org gets its own namespace under LiquidVote (e.g., `UCP.LiquidVote@`, `Unifor.LiquidVote@`)
- Tiered pricing scales from small NGOs ($5K/yr) to national parties ($250K+/yr)
- Infrastructure nodes can mine/stake on both public and private chains (via merge-mining), but chain capacity is independent
**Consequences:**
- More chains to manage increases orchestration complexity
- GaaS client onboarding requires chain provisioning automation
- Separate SLA and support infrastructure for private clients
- Revenue diversification reduces risk vs. single public-only funding model
**Key quotes:**
> *"There is a way to combine the eco system of LiquidVote's name, with a community currency of the same name... sell exclusive NFT's spawned off the LiquidVote name... also have a Liquidity pool and combine it with DeFi yield farming to raise capital + DAO voting rights."*
> — Monkins, #🏦︱treasury, January 2023

> Source: #🏦︱treasury, Monkins, Jan 2023; Community deliberations on private org usage, Mar 2026; Blain Cellars, Aug 2025

### ADR-009: Voter Gas Faucet for Self-Funding Staking
**Decision:** Voters receive automatic micro-grants from a platform-operated Voter Gas Faucet when they connect to voting chains, enabling staking without purchasing cryptocurrency or requiring government funding
**Context:** Voters are stakers (ADR-007), but staking requires holding native tokens. Citizens should never need to buy crypto or depend on government handouts with strings attached.
**Rationale:**
- Faucet cost is trivially cheap: ~0.01 native units per voter = 1,000 units per riding chain (0.5% of chain output)
- Treasury allocation (15%) generates 30,240 units per chain — covering the faucet 30× over
- Auto-staking immediately amplifies the grant through PoS rewards
- The crypto abstraction layer hides all blockchain mechanics from voters
- The self-funding loop: chain launch → block rewards → faucet → voter staking → treasury replenishment
- No ICO, no token sale, no government grant — the chain generates what it needs
**Consequences:**
- Requires sybil-resistant disbursement (one grant per verified VerusID per chain)
- App must manage local wallets transparently (key storage, auto-staking, invisible tx signing)
- Operating fund must be pre-loaded with sufficient native tokens before each election
- The mechanism is theoretically sound but untested on a live PBaaS chain
> Source: #💬︱general-chat, LukaBloomRox, Jun 2023; #🏦︱treasury, Monkins, Jan 2023; Node economics analysis

### ADR-010: Delegation Reward Economics (Trickle-Up Incentives)
**Decision:** 25% of each delegating voter's staking reward flows up the delegation chain with geometric decay (half-life = 1 hop), incentivizing delegates to accumulate trust and serve as accessible civic representatives
**Context:** LukaBloomRox proposed (WS53, Jun 2023) that "some of the remaining coins that the user mines but doesn't get to keep would accrue up the delegation chain... the first delegate in the chain would receive a larger piece of the pie." The concept was never formalized until now.
**Rationale:**
- Creates a financial incentive for being a responsive, trusted delegate ("lightweight running for office")
- Geometric decay (R(n) = P × 2⁻ⁿ) ensures the DIRECT delegate earns the most — the "inverted pyramid" that rewards proximity, not distance
- Voters who vote directly keep 100% of their staking rewards — delegation is a conscious trade-off
- Computed from the public delegation graph only — compatible with secret ballot (no ballot content needed)
- Perverse incentives mitigated by: VerusID sybil resistance (no sock puppet farming), radioactive decay for inactive delegates, instant recall by delegators, public delegate accountability records, and concentration dashboard
**Consequences:**
- The 80/15/5 chain-level split is unchanged — the delegation pool is carved from within the 80% staker share
- Requires smart contract or consensus-level logic to redistribute staking rewards based on delegation graph
- Creates a new TBD: delegation reward computation engine (must handle cross-chain delegation efficiently)
- Delegates with hundreds of delegations can earn 50–250× a regular voter — meaningful but not corrupting
- The model must be tested for edge cases: circular delegations (blocked by cycle detection), depth limit interactions, fractional delegation (TBD)
> Source: #📝︱working-session-notes, LukaBloomRox, Jun 2023; #💬︱general-chat, LukaBloomRox, Feb 2025; #⬜︱macro-ideas, Google Votes "lightweight campaign" concept, Jan 2023

### ADR-011: Three-Tier Voting + Participation-Scaled Chains + GaaS-Government
**Decision:** Implement three structural innovations to make the financial model viable for continuous multi-level governance at all scales (federal, provincial, municipal, and Shadow Parliament)
**Context:** The full-scale governance cost analysis (§8.7.7) revealed that the original 1-chain-per-vote model is unaffordable for continuous operations (~11,200 government actions/year × 10,000 VRSC = $56M). The model needed structural changes, not just more revenue.
**Rationale:**
- **Three-Tier Voting (all on-chain):** All data is committed to chain for long-term recoverability and distributed archival. Tier 1 (lightweight deliberations) runs on shared persistent PBaaS chains (multi-tenant, transaction fees only). Tier 2 (weighted deliberations) runs on dedicated persistent PBaaS chains per jurisdiction (10,000 VRSC one-time launch). Only Tier 3 (formal referendums crossing a significance threshold) triggers ephemeral PBaaS chain launches with ZK secret ballot. Chain-sharing heuristics (H1–H5) determine when a client outgrows a shared chain. LiquidFeedback tables that map to Verus chain primitives (member, vote, battle, direct_voter, delegating_voter) are retired; the remaining tables operate in the chain-backed distributed PostgreSQL layer.
- **Participation-Scaled Chains:** The 339-chain sharded model is for 30M-voter national events. A Shadow Parliament vote with 5K participants needs 1–5 chains, a provincial referendum needs 10–50, and a municipal vote needs 1–5. Chain count scales to actual expected participation, not worst-case national capacity.
- **GaaS-Government (Stream 6):** Municipalities are customers purchasing governance infrastructure, not cost centers subsidized by the operating fund. Same product and isolation guarantees as GaaS-Private. Converts the biggest cost item (municipal chain launches) into the biggest revenue opportunity ($300K–$6M/year at moderate adoption, 5.7% of 3,500 municipalities).
**Consequences:**
- LV-funded ephemeral chain count reduced by 89% at Scenario D (20,042 → 2,278)
- Shadow Parliament annual cost reduced from $56M to ~340K VRSC one-time (shared+dedicated chains) + negligible tx fees for Tier 1+2, plus Tier 3 ephemeral chains
- Revenue model expanded from 5 to 6 streams; Year 5+ total revenue: $1.3M–$10.6M
- Scenario D ("impractical") becomes "ambitious but achievable" (15–30% likelihood)
- Three new requirements added: FND-011 (Three-Tier Voting), FND-012 (Participation-Scaled Chains), FND-013 (GaaS-Government)
- VRSC-denominated chain decision (TBD #31) remains P0 as amplifier — model works without it but is structurally profitable with it
- Key execution risk shifts from technology to business development (GaaS-Government sales)
> Source: Scalable governance economics brainstorm, Mar 2026; Financial model gap analysis (§8.7.7); LiquidFeedback quorum documentation; Canada municipal governance data (Statistics Canada, FCM)

---

## 12. TBDs and Open Architectural Questions

| # | Question | Impact | Priority |
|---|----------|--------|----------|
| 1 | **Distributed PostgreSQL partner** — MangrovesDB gone, who replaces? | Critical — blocks distributed data layer | P0 |
| 2 | **Native chain vs chain-backed PostgreSQL data boundary** — which data types are stored as Verus chain primitives and which go in chain-backed distributed PostgreSQL? All data is on-chain; boundary is between storage mechanisms, not on/off-chain. | Architecture-defining | P0 |
| 3 | **Transitive delegation implementation** — exact vote counting in chains | Core algorithm design | P1 |
| 4 | **Fractional delegation** — implement or defer? Impact on one-person-one-vote? | Feature scope | P1 |
| 5 | **ZK circuit design** — specific circuits for ballot eligibility proofs | Implementation-blocking | P1 |
| 6 | **Government bill feed ingestion** — scraping vs API vs manual for Shadow Parliament? | Feature design | P2 |
| 7 | **Content moderation** — policy for decentralized platform with legal content liability? | Legal/operational | P2 |
| 8 | **Verus 11KB transaction limit** — sufficient for all use cases? Workarounds? | Potential constraint | P2 |
| 9 | **AI agent delegation** — should this be in scope? | Future feature scope | P3 |
| 10 | **Mobile mining feasibility** — VerusHash 2.2 saturates all CPU cores; phone unusable during mining. Dedicated device? Throttled mining? Overnight-only? | Self-funding model, critical constraint | P1 |
| 11 | **Delegation reward computation** — How to efficiently redistribute staking rewards up the delegation DAG with geometric decay across potentially 339 chains? Consensus-level logic vs smart contract vs chain-backed computation with on-chain settlement? | Delegation economics, cross-chain performance | P1 |
| 12 | **VRSC-denominated chain economics** — Should voting chains use VRSC as their currency (making chain launches net-positive at 3× return) or mint custom native tokens (requiring conversion)? This single decision determines whether the full-scale governance model is self-funding or requires external capital. Model is now viable without it (ADR-011) but structurally profitable with it. | Entire funding model viability | P0 |
| 13 | **Shadow Parliament vote significance threshold** — Designed: ≥5% of eligible riding population in Tier 2 deliberation AND ≥2/3 supermajority to escalate to Tier 3 (ADR-011). Exact percentages need community deliberation and testing. Threshold may vary by jurisdiction level (federal vs. municipal). | Cost model, democratic access tradeoff | P1 |
| 14 | **Tier 2 dedicated chain provisioning** — How to provision and manage dedicated persistent PBaaS chains for Tier 2 jurisdictions. Automated launch when chain-sharing heuristics (H1–H5) indicate a client has outgrown a shared chain. Migration path from shared to dedicated. | Three-tier voting implementation | P1 |
| 15 | **Participation estimation model** — How to forecast expected voter turnout for non-national events to size the ephemeral chain fleet correctly. Under-provision = capacity failure. Over-provision = wasted VRSC. | Participation-scaled chains (ADR-011) | P1 |
| 16 | **GaaS-Government procurement cycle** — Municipal procurement has different lead times, contracting requirements, and accountability standards than private-sector GaaS. Pricing model validated but sales process undesigned. | Stream 6 revenue timeline | P2 |
| 17 | **Non-custodial staking for light-client voters** — Verus staking requires a full node. Voter mobile apps run a light client (Electrum-mode). Design the non-custodial staking pool mechanism whereby infrastructure nodes stake on behalf of voters without acquiring spending authority over voter funds. Must integrate with VerusID authority model. | Voter node economics, §1.4.1, §4.4.2 | P1 |

---

*This proto-architecture document represents the current best understanding of the LiquidVote system architecture, synthesized from 4 years of community deliberation. All decisions are traceable to specific Discord discussions and working sessions. This document will undergo significant revision as formal design begins.*

---

## Version History

| Version | Date | Author | Summary of Changes |
|---------|------|--------|--------------------|
| 1.0 | 2026-03-16 | Myles Dear | Initial architecture: 11 ADRs, 5-layer stack, data boundary model, evaluated technologies, TBD register (17 items). Incorporates all-on-chain principle, LF table retirement, chain-sharing heuristics (H1–H5), three-tier + participation-scaled + GaaS-Gov innovations (ADR-011), Vocdoni evaluated-not-selected (ADR-006), PII data classification, non-custodial staking (TBD #17). |
