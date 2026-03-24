# LiquidVote Proto-Implementation Guide

> **Document Status:** PROTO — Implementation strategies, technology choices, deployment configurations, and build phasing derived from Discord deliberations, working sessions, and community research. Not a formal implementation plan; contains significant TBDs.
>
> **Purpose:** Translate the proto-design into actionable technology decisions, sprint plans, deployment configurations, and testing strategies. For conceptual models, data structures, and subsystem designs, see [04-PROTO_DESIGN.md](04-PROTO_DESIGN.md).

---

## Table of Contents

1. [Implementation Strategy](#1-implementation-strategy)
2. [Frontend Implementation](#2-frontend-implementation)
3. [Node & Deployment](#3-node--deployment)
4. [Stress Testing Plan](#4-stress-testing-plan)
5. [Implementation Phasing](#5-implementation-phasing)
6. [Technical Debt & Risks](#6-technical-debt--risks)
7. [All Open TBDs](#7-all-open-tbds)

---

## 1. Implementation Strategy

### Build Order (Dependency-Driven)

```
Sprint 0: Local Dev Environment
  └─ Docker Compose: Verus testnet + PostgreSQL + LiquidFeedback
     └─ Validate: LF runs correctly in containerized environment
     └─ Output: docker-compose.yml, seed data scripts

Sprint 1: VerusID ↔ LiquidFeedback Auth Bridge
  └─ Replace LF member authentication with VerusID
  └─ Validate: user can register via VerusID, login, see LF dashboard
  └─ Output: auth adapter module

Sprint 2: Jurisdiction/Geographic Scoping
  └─ Add jurisdiction hierarchy to LF schema
  └─ FOAM integration (or simpler geo-IP fallback)
  └─ Validate: issues visible only to correct jurisdiction
  └─ Output: jurisdiction module

Sprint 3: ZK Secret Ballot Prototype
  └─ Design ZK circuits for ballot eligibility
  └─ Integrate with Verus ZK transactions
  └─ Validate: secret vote + verifiable result
  └─ Output: ZK voting module

Sprint 4: Learning System MVP
  └─ Course tree, quizzes, badge issuance
  └─ Validate: user completes course → earns badge → unlocks topic
  └─ Output: learning module

Sprint 5: Distributed Database Layer
  └─ Deploy WLC consensus across multiple nodes
  └─ Validate: write on node A, read on node B, no data loss
  └─ Output: distributed DB deployment scripts
```

### Technology Stack Summary

| Layer | Technology | Language | Status |
|-------|-----------|----------|--------|
| Frontend | Angular 17+ | TypeScript | Chosen |
| Mobile | Cordova (wrapping Angular) | TypeScript | Chosen |
| Backend API | Django REST Framework | Python | Discussed (TBD: vs LF's native Lua) |
| Deliberation Engine | LiquidFeedback | Lua/C | Existing (to be extended) |
| Database | PostgreSQL 16+ | SQL | Existing (to be distributed) |
| Blockchain | Verus (verusd) | C++ | Existing |
| Blockchain SDK | verus-typescript-primitives | TypeScript | Existing |
| ZK Circuits | TBD (Circom? Verus-native?) | TBD | Research phase |
| On-chain Indexer | The Graph | AssemblyScript | Chosen |
| Courseware Source | Markdown + Sphinx RST | — | Discussed |
| AI Video | Synthesia/HeyGen | API | Discussed |
| Test Framework | SmallBank + TPC-C + Chaos Monkey | Various | Discussed |

---

## 2. Frontend Implementation

### 2.1 Angular SPA Architecture

```
src/
├── app/
│   ├── core/
│   │   ├── auth/          # VerusID authentication service
│   │   ├── verus/         # Verus RPC client
│   │   ├── api/           # REST/GraphQL client
│   │   └── websocket/     # Real-time update service
│   │
│   ├── features/
│   │   ├── dashboard/     # Personalized issue feed
│   │   ├── deliberation/  # Issue/initiative discussion
│   │   ├── voting/        # Ballot submission + results
│   │   ├── delegation/    # Delegation management + chord diagram
│   │   ├── learning/      # Course tree + video + quizzes
│   │   ├── profile/       # Identity + credentials + badges
│   │   ├── parliament/    # Shadow parliament bill tracker
│   │   └── admin/         # Node management (for operators)
│   │
│   ├── shared/
│   │   ├── components/    # Reusable UI components
│   │   ├── directives/    # WCAG accessibility directives
│   │   └── pipes/         # Data transformation pipes
│   │
│   └── app.routes.ts      # Lazy-loaded feature routes
│
├── assets/
│   ├── i18n/              # English + French translations
│   └── themes/            # Light/dark/high-contrast
│
└── environments/          # Dev/staging/prod configs
```

### 2.2 Key UI Components

| Component | Purpose | Priority |
|-----------|---------|----------|
| Interest Feed | Personalized issue feed based on topics, jurisdiction | P0 |
| Ballot Card | Vote submission with ranked-choice drag-and-drop | P0 |
| Delegation Manager | Topic-based delegate picker + chord diagram | P0 |
| Issue Timeline | Phase progress indicator (discussion → vote → result) | P0 |
| Course Player | Video + text + quiz inline player | P1 |
| Badge Showcase | Public credential display | P1 |
| Bill Tracker | Government bills with citizen vote status | P1 |
| Node Dashboard | For home node operators: status, peers, sync | P2 |

### 2.3 Cordova Mobile Wrapper

The Angular SPA wraps in Cordova for mobile deployment:
- Access to device camera (ID scanning for KYC)
- Push notifications (vote deadlines, new bills)
- Verus mining (self-funding model — dedicated device only; see [04-PROTO_DESIGN.md §8](04-PROTO_DESIGN.md#8-self-funding-model-design))
- Offline-capable for reading (service worker caching)
> Source: #⌨︱software-dev, WS35

---

## 3. Node & Deployment

### 3.1 Docker Compose Stack

```yaml
# Target: home-hosted node
version: '3.9'
services:
  verusd:
    image: liquidvote/verusd:latest
    volumes:
      - verus-data:/home/verus/.komodo/VRSC
    ports:
      - "27485:27485"  # P2P
      - "27486:27486"  # RPC
    environment:
      - MINING_THREADS=2
      - STAKING=1

  postgres:
    image: liquidvote/postgres-lv:latest  # PG + LF schema + LV extensions
    volumes:
      - pg-data:/var/lib/postgresql/data
    environment:
      - POSTGRES_DB=liquidvote
      - WLC_PEERS=node-b.example.com,node-c.example.com

  liquidvote-api:
    image: liquidvote/api:latest
    depends_on:
      - postgres
      - verusd
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://lv:lv@postgres/liquidvote
      - VERUS_RPC=http://verusd:27486

  liquidvote-web:
    image: liquidvote/web:latest
    depends_on:
      - liquidvote-api
    ports:
      - "443:443"
      - "80:80"

  the-graph-node:
    image: graphprotocol/graph-node
    depends_on:
      - postgres
    environment:
      - ethereum=verus:http://verusd:27486

volumes:
  verus-data:
  pg-data:
```

### 3.2 Home Node Setup Guide (Conceptual)

```
NODE CLASSES (see 04-PROTO_DESIGN.md §8.1 for full taxonomy):

  Infrastructure Node (the primary home-hosted unit):
    - Full Verus node (mining + staking + ZK + API)
    - PostgreSQL (distributed via WLC)
    - LiquidVote API + web server
    - Merge-mines up to 22 PBaaS chains simultaneously
    - Stakes on LiquidVote + all active voting chains
    - Runs 24/7

  Dedicated Mining Device (supplementary):
    - VerusHash 2.2 PoW mining only
    - CellHasher rig (old phone, SBC) or old desktop
    - Connected to LiquidVote mining pool
    - 70/20/10 reward split (owner/treasury/content)

PREREQUISITES (Infrastructure Node):
  - Linux machine (Raspberry Pi 5 / Orange Pi 5 / old desktop / NUC)
  - 4+ CPU cores (8+ recommended for mining)
  - 8 GB RAM minimum (16 GB recommended)
  - 200+ GB SSD storage
  - Broadband internet (25+ Mbps)
  - UPS (recommended)

INSTALLATION:
  1. Download LiquidVote node installer (Snap/Flatpak/AppImage)
  2. Run setup wizard:
     a. Choose jurisdiction (auto-detect via IP, confirm)
     b. Set mining intensity (low/medium/high)
     c. Set merge-mining band (auto-assigned by orchestrator, or manual)
     d. Import or create VerusID
  3. Node syncs Verus chain + LiquidVote chain + PostgreSQL bootstrap
  4. Node joins WLC peer network
  5. Dashboard shows: sync status, mining revenue, staking revenue,
     treasury contribution, peer count, merge-mining band, chain count
  6. During referendum: orchestrator assigns riding chains to mine/stake
```
> Source: #⌨︱software-dev, LukaBloomRox, May 2024

---

## 4. Stress Testing Plan

### 4.1 Benchmarks (from ChainifyDB research)

| Benchmark | Purpose | Source |
|-----------|---------|--------|
| SmallBank | Financial transaction simulation; stress DB throughput | ChainifyDB paper |
| TPC-C | OLTP workload standard | Database industry standard |
| YCSB | Key-value/NoSQL workload | Yahoo Cloud |

### 4.2 LiquidVote-Specific Tests

```
TEST SUITE: National Referendum Simulation
─────────────────────────────────────────

Test 1: Concurrent Voter Load
  • Simulate 1,000,000 voters submitting ZK ballots in 7-day window
  • Target: < 5 second ballot confirmation
  • Measure: TPS, latency P99, node memory/CPU

Test 2: Delegation Cascade
  • Create deep delegation chains (10+ hops, 100K delegators)
  • Trigger mass re-delegation (delegate scandal scenario)
  • Target: re-calculation completes in < 60 seconds

Test 3: DDoS Resilience
  • Target: 10x normal traffic for 1 hour
  • Measure: availability %, latency degradation
  • Method: distributed load generators

Test 4: Chaos Monkey
  • Randomly kill nodes during active voting
  • Target: zero data loss, < 30 second recovery
  • Verify: WLC consensus maintains consistency

Test 5: Byzantine Node
  • Inject malicious node sending false consensus messages
  • Target: system detects and excludes within 3 rounds
  • Verify: no invalid data committed

Test 6: Network Partition
  • Split node network into two isolated groups
  • Reunite after 1 hour
  • Target: automatic reconciliation, no data divergence

Test 7: Multi-Chain Merge-Mining Load
  • Spin up 339 test chains (simulating national referendum)
  • Assign 100 miners to 16 merge-mining bands (22 chains each)
  • Target: all chains produce blocks within 2× expected block time
  • Measure: block production rate, orphan rate, notarization latency

Test 8: Riding-to-Tally Cross-Chain Rollup
  • 338 riding chains post result payloads to tally chain
  • Target: all 338 results received and verified within 1 hour
  • Verify: summed Schulze matrix matches independent full recount

Test 9: Mass Voter-Staker Onboarding
  • Simulate 100K voters connecting to a single riding chain over 1 hour
  • All voters stake and submit ZK ballots
  • Target: < 10 second ballot confirmation at 95th percentile
  • Measure: staker registration rate, chain bandwidth utilization

Test 10: Node Seizure Simulation (Censorship Resistance)
  • Operating with 100 infrastructure nodes
  • Kill 70% of nodes simultaneously (simulating coordinated seizure)
  • Target: remaining 30 nodes maintain chain continuity
  • Verify: no data loss, new blocks produced within 5 minutes
  • Verify: new nodes can bootstrap from surviving network

Test 11: Mining Pool Revenue Accounting
  • 1,000 simulated mining devices contributing to pool for 7 days
  • Verify: 70/20/10 split calculated correctly for each device
  • Verify: treasury allocation aggregated accurately
  • Verify: device disconnection/reconnection handled gracefully

Test 12: Treasury Allocation on Voting Chains
  • Launch 10 test voting chains with 80/15/5 reward split
  • Run for 1,000 blocks each
  • Verify: staker rewards = 80% of total block rewards
  • Verify: treasury wallet = 15% of total block rewards
  • Verify: content fund wallet = 5% of total block rewards

Test 13: Voter Gas Faucet Under Load
  • Launch 1 test voting chain
  • Simulate 100,000 voters connecting within 2-hour window
  • Verify: each voter receives exactly 0.01 native units (no double-disbursement)
  • Verify: faucet rate-limits to prevent sybil draining
  • Verify: voters can submit ballot tx within 60 seconds of connecting
  • Verify: total faucet disbursement ≤ 1,000 native units
  • Verify: voter sees zero crypto UI — only civic interface

Test 14: Public/Private Chain Resource Isolation
  • Launch 5 public voting chains + 3 private GaaS chains simultaneously
  • Saturate private chains with maximum tx load (simulate large private election)
  • Verify: public chain TPS, block time, and confirmation latency unchanged
  • Verify: zero cross-chain resource contention at infrastructure node level
  • Measure: public chain performance during private chain peak vs baseline
```
> Source: #StressTesting, LukaBloomRox, Apr 2023; Node economics analysis

---

## 5. Implementation Phasing

### Phase 1: Foundation (Months 1-4)
- [ ] Containerized LiquidFeedback running locally
- [ ] VerusID authentication adapter
- [ ] Basic Angular frontend with issue browsing
- [ ] Single-node PostgreSQL (no consensus yet)
- [ ] Verus testnet integration

### Phase 2: Core Features (Months 5-8)
- [ ] Jurisdiction hierarchy
- [ ] Topic-based delegation with visualization
- [ ] Learning system MVP (3 foundational courses)
- [ ] Shadow Parliament feed (federal only)

### Phase 3: Decentralization (Months 9-12)
- [ ] Multi-node deployment (10–20 home infrastructure nodes across 3–5 provinces)
- [ ] 10–50 dedicated mining devices operating in LiquidVote mining pool
- [ ] WLC consensus layer
- [ ] ZK secret ballot prototype
- [ ] Mobile app (Cordova wrapper)
- [ ] Mining pool software (device registration, reward splitting 70/20/10)

### Phase 4: Scale (Months 13-18)
- [ ] PBaaS ephemeral voting chains (single-chain pattern for municipal/provincial)
- [ ] Multi-chain referendum orchestrator (riding-sharded pattern — see 04-PROTO_DESIGN.md §4.5)
- [ ] Participation-scaled chain sizing (see §8.11.2 — fleet sized to expected turnout, not worst-case)
- [ ] Cross-chain result rollup (riding → tally chain aggregation)
- [ ] Merge-mining band assignment orchestrator (partition 339 chains into 22-chain bands)
- [ ] 50–200 infrastructure nodes across 8–10 provinces + 5–10 international
- [ ] 100–500 dedicated mining devices in pool
- [ ] ≥100 active PoW miners during referendum events
- [ ] Voting chain treasury allocation (80/15/5 split defined at chain launch)
- [ ] Three-tier voting architecture (Tier 1 shared persistent chain, Tier 2 dedicated persistent chain, Tier 3 ephemeral chain — see §8.11.1)
- [ ] Chain-sharing heuristics engine (H1–H5 threshold evaluation, shared-to-dedicated migration — see §8.11.1)
- [ ] LF table retirement: member, vote, battle, direct_voter, delegating_voter replaced by Verus chain primitives (see §7.0)
- [ ] Significance threshold integration with LiquidFeedback quorum mechanics
- [ ] Full gamification tree (20+ courses)
- [ ] Provincial + municipal bill feeds
- [ ] Cloud surge node auto-provisioning (Digital Ocean API)
- [ ] Voter Gas Faucet operational (auto-funded staking, sybil protection)
- [ ] Crypto abstraction layer (invisible wallet, auto-staking, silent tx signing)
- [ ] Stress testing complete (including multi-chain referendum, faucet load, chain isolation)

### Phase 5: Production (Months 19-24)
- [ ] Public launch
- [ ] Government KYC integration
- [ ] 200–1,000 infrastructure nodes across all 13 provinces/territories + 20–50 international
- [ ] 500–2,000 dedicated mining devices
- [ ] GaaS-Private: first political party / union / co-op on dedicated private chain
- [ ] GaaS-Government: first 2–5 municipal pilots (cities paying for citizen governance — see §8.11.3)
- [ ] Public/private chain separation verified under dual load
- [ ] Complete bilingual support
- [ ] Independent security audit

---

## 6. Security Implementation

> **Whitepaper reference:** [WHITEPAPER.md §15 — Security & Resilience](WHITEPAPER.md#15-security--resilience)
> **Design reference:** [04-PROTO_DESIGN.md §10 — Security Design](04-PROTO_DESIGN.md#10-security-design)

The whitepaper defines the threat model and attack surface philosophy. The proto-design specifies per-subsystem defenses and the independent audit scope. This section translates those into implementation tasks, security testing, and operational procedures.

### 6.1 Security-Critical Implementation Tasks

These tasks are extracted from the phased delivery (§5) and organized by security priority:

| Phase | Task | Security Property | Design Ref |
|-------|------|-------------------|------------|
| 1 | VerusID authentication adapter | Identity uniqueness | §10.2.1 |
| 2 | Topic-based delegation with cycle detection | No delegation amplification | §10.2.2 |
| 3 | ZK secret ballot prototype | Vote privacy | §10.2.2 |
| 3 | WLC consensus layer | Database tamper resistance | §10.2.3 |
| 3 | Mining pool reward splitting (70/20/10) | Economic integrity | §10.2.5 |
| 4 | Voter Gas Faucet (sybil-protected disbursement) | Anti-sybil economics | §10.2.1, §10.2.5 |
| 4 | Voting chain treasury allocation (80/15/5) | Economic integrity | §10.2.5 |
| 4 | LF table retirement (vote, battle, member → Verus L1) | Attack surface minimization | §10.1 |
| 4 | Cross-chain result rollup | Result integrity | §10.2.2 |
| 5 | Government KYC integration | Identity assurance | §10.2.1 |
| 5 | Independent security audit | All properties | §10.4 |

### 6.2 Security Test Matrix

These tests (from §4.2) map to specific threat defenses:

| Test | Threat Covered | Pass Criteria |
|------|---------------|---------------|
| Test 5: Byzantine Node | 51% attack, consensus manipulation | Malicious node excluded within 3 rounds; no invalid data committed |
| Test 6: Network Partition | Database tampering, split-brain | Automatic reconciliation after 1 hour partition; no data divergence |
| Test 10: Node Seizure Simulation | Government shutdown | 30% surviving nodes maintain chain continuity within 5 minutes |
| Test 3: DDoS Resilience | DDoS | Availability >99% under 10x normal traffic for 1 hour |
| Test 13: Voter Gas Faucet Under Load | Sybil draining | Zero double-disbursement; total ≤ 1,000 native units for 100K voters |
| Test 14: Public/Private Chain Isolation | Cross-tenant information leakage | Zero cross-chain resource contention; zero data leakage |

### 6.3 Pre-Production Security Checklist

Before production launch (Phase 5), ALL of the following must be completed:

- [ ] Independent security audit completed (scope per proto-design §10.4)
- [ ] ZK ballot circuit formally verified (soundness + completeness + zero-knowledge)
- [ ] Namespace key (LiquidVote@) protected with multisig + vault + documented rotation procedure
- [ ] All security tests (§6.2) passing on testnet with realistic load
- [ ] Node seizure simulation (Test 10) validated at ≥200 node scale
- [ ] KYC partner verification flow audited for false-attestation paths
- [ ] Voter Gas Faucet sybil resistance validated (Test 13)
- [ ] Cross-chain result rollup validated against independent recount (Test 8)
- [ ] Chain wind-down procedure tested end-to-end including SWEEP step if applicable (§8.7.2a in proto-design)
- [ ] Penetration test by external firm covering web app, API, and node infrastructure
- [ ] Incident response plan documented (key compromise, node seizure, consensus failure)

---

## 7. Technical Debt & Risks

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|-----------|
| No distributed DB partner | Blocks decentralization | HIGH | Build minimal WLC layer in-house; continue partner search |
| LiquidFeedback Lua codebase complexity | Slow integration | MEDIUM | Invest in LF source study; consider Python/TS middleware layer |
| Verus ecosystem changes | API breaking changes | LOW | Pin verusd version; active community engagement |
| ZK circuit design complexity | Delays secret ballot | MEDIUM | Start with open ballots; iterate ZK design in parallel |
| Volunteer burnout (from history) | Project stalls | HIGH | Clear milestones; focus on MVPs; paid contributors when funded |
| Regulatory uncertainty | Legal risk for binding votes | MEDIUM | Start with advisory voting; legal counsel for binding |

---

## 8. All Open TBDs

| # | TBD | Subsystem | Priority | Depends On |
|---|-----|-----------|----------|-----------|
| 1 | Distributed PostgreSQL partner or in-house WLC build | Database | P0 | — |
| 2 | Exact ZK circuit design for ballot eligibility | Voting | P0 | Verus ZK research |
| 3 | Django vs Lua backend decision (wrapper or replace?) | Backend | P0 | LF source code study |
| 4 | Fractional delegation: yes or no? | Delegation | P1 | Legal opinion on 1-person-1-vote |
| 5 | Government bill feed API details per province | Shadow Parliament | P1 | Web scraping research |
| 6 | Decoy ballot ZK circuit design | Voting | P2 | TBD #2 |
| 7 | FOAM vs simpler geolocation for jurisdiction | Identity | P2 | FOAM API evaluation |
| 8 | AI video pipeline vendor (Synthesia vs HeyGen vs open-source) | Learning | P2 | Budget |
| 9 | Content moderation policy | Deliberation | P2 | Legal counsel |
| 10 | AI agent delegation protocol | Delegation | P3 | Future research |
| 11 | Exact mining revenue split percentages | Funding | P2 | Economic modeling |
| 12 | Verus 11KB transaction limit workarounds | Infrastructure | P2 | Verus team consultation |
| 13 | Paper ZKP ballot detailed protocol | Accessibility | P3 | TBD #2 |
| 14 | The Graph subgraph schema for Verus data | Frontend | P2 | Verus indexing research |
| 15 | Threshold decryption scheme for vote tallying | Voting | P1 | Cryptography research |
| 16 | Multi-chain referendum orchestrator implementation | Voting | P1 | PBaaS chain launch automation, cross-chain tx reliability |
| 17 | Riding-to-tally cross-chain result posting protocol | Voting | P1 | TBD #15, Verus sendcurrency memo/OP_RETURN payload format |
| 18 | Adaptive sharding tier selection algorithm | Voting | P2 | Voter volume projection, cost optimization |
| 19 | PBaaS chain treasury allocation configuration | Funding | P1 | Verus team consultation on rewardaddress / treasury split parameters at chain launch |
| 20 | Mining pool software (device registration, reward distribution, monitoring) | Funding | P1 | Pool architecture design, VRSC payout mechanics |
| 21 | Merge-mining band assignment algorithm | Infrastructure | P1 | Chain orchestrator, miner registration protocol |
| 22 | Node recruitment strategy (how to get 200+ homes) | Operations | P1 | Community outreach plan, node operator incentive design |
| 23 | International node hosting agreements (outside Canadian jurisdiction) | Infrastructure | P2 | Legal counsel, partner identification in US/EU |
| 24 | GaaS pricing model, contract templates, and onboarding workflow | Funding | P2 | Legal counsel, market research on political party/union/co-op budgets |
| 25 | Voter Gas Faucet smart disbursement (rate limiting, sybil protection, balance tracking) | Funding | P1 | VerusID voter verification, chain launch automation |
| 26 | Crypto abstraction layer (wallet management, auto-staking, invisible tx signing) | Frontend | P1 | Verus RPC integration, mobile app wallet SDK |
| 27 | Public/private chain resource isolation verification (capacity testing under dual load) | Infrastructure | P2 | GaaS chain launch capability, stress testing framework |
| 28 | GaaS client chain provisioning automation (chain launch, namespace setup, node assignment) | Infrastructure | P2 | PBaaS chain launch automation, VerusID namespace management |
| 29 | Delegation reward computation engine (redistribute staking rewards up delegation DAG with geometric decay) | Delegation | P1 | Delegation graph traversal, staking reward distribution, cross-chain delegation handling |
| 30 | Delegation reward edge-case testing (cycle detection interaction, depth limit cap, fractional delegation if adopted, radioactive decay interaction) | Delegation | P2 | TBD #29, DEL-008 requirement, perverse incentive stress testing |
| 31 | VRSC-denominated chain decision: should voting chains use VRSC directly as their currency or mint custom native tokens? Determines whether chain launches are net-positive (3× return) or require external conversion. Model is now viable without it (§8.11 three innovations) but structurally profitable with it. | Funding | P0 | Verus team consultation, chain launch configuration, §8.7.7 analysis, §8.11 |
| 32 | Shadow Parliament significance threshold tuning: the design specifies ≥5% participation + ≥2/3 supermajority for Tier 3 escalation (§8.11.1). These percentages need community deliberation and testing. May need different thresholds per jurisdiction level (federal vs. municipal). | Deliberation | P1 | LiquidFeedback quorum mechanics, §8.11.1, community deliberation |
| 33 | Municipal self-service model: resolved as GaaS-Government (Stream 6, §8.11.3). Cities are customers purchasing governance infrastructure. Pricing designed. Remaining work: municipal procurement cycle research, contract templates, pilot city identification. | Funding | P2 | GaaS-Government pricing (§8.11.3), §8.10.2, municipal procurement cycle research |
| 34 | Tier 2 dedicated chain provisioning: design automated launch and management of dedicated persistent PBaaS chains for Tier 2 jurisdictions. Triggered when chain-sharing heuristics (H1–H5) indicate a client has outgrown a shared chain. Must include migration path from shared to dedicated chain (data continuity, VerusID re-mapping). | Voting | P1 | Chain-sharing heuristics (§8.11.1), PBaaS chain launch automation, chain orchestrator |
| 35 | Participation estimation model: build a forecasting system to size the ephemeral chain fleet for non-national events. Inputs: jurisdiction population, historical turnout, delegation depth, topic salience. Under-provision = capacity failure; over-provision = wasted VRSC. | Infrastructure | P1 | Historical election data, LiquidFeedback participation metrics, chain orchestrator |
| 36 | GaaS-Government pilot identification: identify 2–5 progressive municipalities willing to pilot LiquidVote citizen engagement. Target: cities with existing digital engagement programs or councils that have discussed participatory budgeting. | Funding | P2 | Municipal government research, FCM contacts, existing participatory budget programs |

---

*This proto-implementation guide translates the [design](04-PROTO_DESIGN.md) into actionable technology decisions, deployment configurations, and build phasing. Implementation should follow the phased approach in Section 5, with each phase delivering testable increments.*

---

## Version History

| Version | Date | Author | Summary of Changes |
|---------|------|--------|--------------------|
| 1.0 | 2026-03-16 | Myles Dear | Initial implementation plan: technology selections, 5 sprint definitions (Identity, Delegation+Deliberation, ZK Secret Ballot, Learning+Shadow Parliament, Database+Infrastructure), 5-phase delivery roadmap, testing strategy, TBD register (36 items). Vocdoni sprint removed; sprints renumbered. |
| 1.1 | 2026-03-24 | Myles Dear | Added §6 Security Implementation: security-critical task matrix, security test matrix mapped to threats, pre-production security checklist. Sections renumbered (former §6→§7, §7→§8). Cross-references to WHITEPAPER.md §15 and 04-PROTO_DESIGN.md §10. |
