# LiquidVote Proto-Design

> **Document Status:** PROTO — Design-level specifications derived from Discord deliberations, working sessions, and community research. Not a formal design document; contains significant TBDs.
>
> **Purpose:** Define the conceptual models, data structures, interaction patterns, and subsystem designs for each major component of LiquidVote. For technology choices, sprint plans, deployment configurations, and build strategy, see [05-PROTO_IMPLEMENTATION.md](05-PROTO_IMPLEMENTATION.md).

---

## Table of Contents

1. [Identity Subsystem Design](#1-identity-subsystem-design)
   - [1.4 Client Application Architecture & PII Data Management](#14-client-application-architecture--pii-data-management)
2. [Delegation Subsystem Design](#2-delegation-subsystem-design)
3. [Deliberation Subsystem Design](#3-deliberation-subsystem-design)
4. [Voting Subsystem Design](#4-voting-subsystem-design)
   - [4.4 PBaaS Voting Chain Lifecycle Design](#44-pbaas-voting-chain-lifecycle-design)
   - [4.5 Multi-Chain Referendum Architecture](#45-multi-chain-referendum-architecture)
5. [Learning & Gamification Subsystem Design](#5-learning--gamification-subsystem-design)
6. [Shadow Parliament Subsystem Design](#6-shadow-parliament-subsystem-design)
7. [Database Layer Design](#7-database-layer-design)
8. [Node Economics, Infrastructure Requirements & Funding Model](#8-node-economics-infrastructure-requirements--funding-model)
   - [8.1 Node Roles and Populations](#81-node-roles-and-populations)
   - [8.2 PoW Coverage: Merge-Mining Arithmetic](#82-pow-coverage-merge-mining-arithmetic)
   - [8.3 PoS Coverage: Voters ARE the Validators](#83-pos-coverage-voters-are-the-validators)
   - [8.4 Censorship Resistance: How Many Home Nodes?](#84-censorship-resistance-how-many-home-nodes)
   - [8.5 Can a Node Mine AND Validate Multiple Chains?](#85-can-a-node-mine-and-validate-multiple-chains)
   - [8.6 Staking Treasury Allocation](#86-staking-treasury-allocation-can-stakers-be-taxed)
   - [8.7 Comprehensive Funding Model at Scale](#87-comprehensive-funding-model-at-scale)
   - [8.8 Mobile Mining (Revised Role)](#88-mobile-mining-revised-role)
   - [8.9 Voter Gas Bootstrap: Self-Funding Public Staking](#89-voter-gas-bootstrap-self-funding-public-staking)
   - [8.10 Public/Private Chain Separation & Governance-as-a-Service](#810-publicprivate-chain-separation--governance-as-a-service)
   - [8.11 Scalable Governance Economics: Resolving the Full-Scale Gap](#811-scalable-governance-economics-resolving-the-full-scale-gap)
9. [Accessibility Design](#9-accessibility-design)
10. [Security Design](#10-security-design)

## Table of Figures

| Figure | Title | Section |
|--------|-------|---------|
| 1 | Trust Boundary Diagram | [§10.3 Security Design](#103-trust-boundary-diagram) |

---

## 1. Identity Subsystem Design

### 1.1 VerusID Integration

**Concept:** Every LiquidVote user is represented by a VerusID in the `LiquidVote@` namespace hierarchy.

**Registration Flow:**

```
User visits LiquidVote.ca
   │
   ├─► Has VerusID?
   │     YES → Link existing VerusID to LV account
   │     NO  → Create VerusID (LV provides UX wrapper)
   │
   ▼
User chooses KYC level:
   │
   ├─ Level 0: Email/phone verification only
   │    → Can: view content, participate in polls
   │
   ├─ Level 1: Community KYC ("insipid KYC")
   │    → Phone + email + social graph attestation
   │    → Can: deliberate, delegate, poll
   │
   ├─ Level 2: Partner KYC (valu.earth or equivalent)
   │    → Government ID + biometric
   │    → Can: all of above + binding votes
   │
   └─ Level 3: In-person verification
        → For high-trust roles (election officials, credential issuers)
```
> Source: WS41, Mar 2023; #🧑‍🤝‍🧑︱governance, Oct 2022

### 1.2 Liveness Implementation

**Problem:** Dead people voting, abandoned delegations accumulating power.

**Design:**

```python
# Pseudocode for liveness system

class LivenessManager:
    ATTESTATION_INTERVAL = 365  # days
    GRACE_PERIOD = 90  # days after missed attestation

    def check_liveness(self, verus_id: str) -> LivenessStatus:
        last_attestation = self.get_last_attestation(verus_id)
        days_since = (now() - last_attestation).days

        if days_since <= self.ATTESTATION_INTERVAL:
            return ALIVE
        elif days_since <= self.ATTESTATION_INTERVAL + self.GRACE_PERIOD:
            return GRACE_PERIOD  # delegations still active, warnings sent
        else:
            return INACTIVE  # delegations suspended, votes not counted

    def process_death_notification(self, verus_id: str, authority: str):
        """
        Death notification requires multisig from recognized authority
        (e.g., provincial coroner's office VerusID)
        """
        if self.verify_authority(authority, "death_notification"):
            self.revoke_all_delegations(verus_id)
            self.mark_deceased(verus_id)
            self.freeze_identity(verus_id)
```
> Source: #🧑‍🤝‍🧑︱governance, LukaBloomRox, Oct 2022

### 1.3 Credential Cookie System

**Concept:** W3C Verifiable Credentials attached to VerusID, used as authorization tokens ("cookies") for topic-specific qualification and delegation.

```json
{
  "@context": ["https://www.w3.org/2018/credentials/v1"],
  "type": ["VerifiableCredential", "LiquidVoteQualification"],
  "issuer": "did:verus:LiquidVote@",
  "credentialSubject": {
    "id": "did:verus:voter1.LiquidVote@",
    "qualification": {
      "topic": "environmental-policy",
      "level": 3,
      "courseCompleted": "ENV-301",
      "assessmentScore": 0.87,
      "issuedDate": "2025-06-15"
    }
  },
  "proof": {
    "type": "VerusZKProof",
    "verificationMethod": "did:verus:LiquidVote@#key-1"
  }
}
```
> Source: WS15, Jul 2022; #🔬︱Liquid Democracy

### 1.4 Client Application Architecture & PII Data Management

#### 1.4.1 Verus Light Client on Mobile

> **Whitepaper reference:** [WHITEPAPER.md §17 — How Voters Earn Rewards](WHITEPAPER.md#17-funding--sustainability)

The LiquidVote mobile app embeds a **Verus light client** (Electrum-mode), not a full node. This is a deliberate constraint: a full Verus node (verusd) requires continuous blockchain synchronization, significant storage, and sustained CPU/memory — none of which are reasonable for a citizen's everyday mobile phone.

**Verus light client capabilities (confirmed from Verus documentation):**

| Operation | Light Client | Full Node (Desktop) |
|-----------|:---:|:---:|
| Send/receive public transactions | ✅ | ✅ |
| Manage VerusID (view, update contentmap) | ✅ | ✅ |
| DeFi conversions (protocol-level AMM) | ✅ | ✅ |
| VerusPay (QR invoice scanning) | ✅ | ✅ |
| Ethereum bridge transfers | ✅ | ✅ |
| Multi-coin wallet | ✅ | ✅ |
| VerusID login (SSID) | ✅ | ✅ |
| **Staking (PoS)** | ❌ | ✅ |
| **Solo mining (PoW)** | ❌ | ✅ |
| **Pool mining (via VerusMiner)** | ✅ (separate app) | ✅ |
| **z-address privacy transactions** | ❌ (limited) | ✅ |
| **Verus Vault (timelock/lock)** | ❌ | ✅ |

**Consequence for voter staking (§4.4.2):** The design describes voter nodes auto-staking during referendums. Since light clients **cannot stake**, voter staking MUST be implemented via one of:
1. **Non-custodial staking pool** — LiquidVote infrastructure nodes operate a staking pool. Voter's UTXO is delegated to the pool via VerusID authority without surrendering private keys. (Preferred — aligns with Verus Synergy Pool model.)
2. **Infrastructure-node proxy staking** — Voter's voting chain balance is held in a VerusID where the infrastructure node's full node can stake on the voter's behalf, with spending authority remaining with the voter's keys.

> **TBD #37:** Exact non-custodial staking mechanism for light-client voters. Must ensure voter retains spending authority while infrastructure nodes provide staking service.

#### 1.4.2 PII Data Classification

PII (Personally Identifiable Information) in LiquidVote falls into two categories: **on-chain public identity** (non-PII) and **device-local PII** (never transmitted to any server or chain).

| Data Item | Storage Location | On-Chain? | PII? | Encrypted? |
|-----------|-----------------|:---------:|:----:|:----------:|
| VerusID friendly name | Verus L1 chain | ✅ | Public (user-chosen pseudonym) | No |
| VerusID i-address | Verus L1 chain | ✅ | No | No |
| VerusID contentmap (badges, credentials) | Verus L1 chain (VDXF) | ✅ | No (ZK-provable attributes) | No |
| Delegation relationships | Verus chain + chain-backed PG | ✅ | No | No |
| Vote ballots | Voting sub-chain | ✅ | No (ZK-anonymous) | ✅ (ZK-encrypted) |
| **Private keys (R-address, z-address)** | **Device only** | ❌ | ✅ | ✅ AES-256 |
| **Seed phrase / mnemonic** | **Device only** | ❌ | ✅ | ✅ AES-256 |
| **Government KYC documents** (ID scans, biometrics) | **Device only** | ❌ | ✅ | ✅ AES-256 |
| **KYC verification attestation** | Verus L1 (VDXF hash only) | Hash only | No (hash is non-reversible) | N/A |
| **Real name / legal identity** | **Device only** | ❌ | ✅ | ✅ AES-256 |
| **Contact info** (email, phone) | **Device only** | ❌ | ✅ | ✅ AES-256 |
| **Geolocation / jurisdiction proof data** | **Device only** | ❌ | ✅ | ✅ AES-256 |
| User preferences (theme, language, feed filters) | **Device only** | ❌ | Low-sensitivity | ✅ AES-256 |

**Principle:** The chain sees only pseudonymous VerusIDs, ZK proofs, and non-reversible hashes. PII never leaves the device except in the user-controlled encrypted backup described below. The KYC verification partner (e.g., valu.earth) confirms a credential attribute; the resulting attestation stored on-chain is a hash that proves "this VerusID is verified to KYC Level 2" without revealing the underlying identity documents.

#### 1.4.3 Device-Local PII Storage Architecture

```
┌──────────────────────────────────────────────────────────┐
│  LiquidVote Mobile App (Cordova/Angular wrapper)          │
│                                                            │
│  ┌────────────────────────────────────────────────────┐   │
│  │  Verus Light Client (Electrum-mode)                 │   │
│  │  ├─ Wallet keys (encrypted in secure storage)       │   │
│  │  ├─ Seed phrase (encrypted, derived at first run)   │   │
│  │  └─ Transaction signing (local, keys never leave)   │   │
│  └────────────────────────────────────────────────────┘   │
│                                                            │
│  ┌────────────────────────────────────────────────────┐   │
│  │  PII Vault (app-level encrypted store)              │   │
│  │  ├─ KYC documents (ID scans, biometrics)            │   │
│  │  ├─ Real name / legal identity                      │   │
│  │  ├─ Contact info (email, phone)                     │   │
│  │  ├─ Geolocation/jurisdiction proof data             │   │
│  │  └─ User preferences                               │   │
│  │                                                      │   │
│  │  Encryption: AES-256-GCM                            │   │
│  │  Key derivation: PBKDF2 from user's app PIN/        │   │
│  │    biometric + device-bound key (Android Keystore    │   │
│  │    / iOS Secure Enclave)                             │   │
│  │  Storage: Platform secure storage API                │   │
│  │    (iOS: Keychain + encrypted files)                 │   │
│  │    (Android: Keystore + EncryptedSharedPreferences)  │   │
│  └────────────────────────────────────────────────────┘   │
│                                                            │
│  Private keys and PII NEVER leave this boundary unless    │
│  the user explicitly initiates an encrypted backup.       │
└──────────────────────────────────────────────────────────┘
```

**Key derivation model:** The encryption key for the PII Vault is derived from two factors:
1. **User knowledge factor** — app PIN or passphrase (minimum 6 digits / 12 characters)
2. **Device-bound factor** — hardware-backed key stored in Android Keystore / iOS Secure Enclave (non-extractable)

This means PII cannot be decrypted even if the device filesystem is cloned, because the hardware-bound key component cannot be extracted.

#### 1.4.4 Encrypted Backup & Recovery

**Design principle:** Local backup by default. Cloud backup only if the user explicitly opts in.

```
┌─────────────────────────────────────────────────────────┐
│                 BACKUP FLOW                               │
│                                                           │
│  User taps "Create Backup" in Settings                    │
│       │                                                   │
│       ▼                                                   │
│  App exports encrypted backup bundle:                     │
│  ┌─────────────────────────────────────────────────────┐ │
│  │  backup-YYYY-MM-DD.lvbackup (encrypted archive)     │ │
│  │  ├─ Wallet seed phrase (re-encrypted for backup)    │ │
│  │  ├─ PII Vault contents                              │ │
│  │  ├─ User preferences                               │ │
│  │  ├─ KYC documents + attestation metadata            │ │
│  │  └─ Delegation preference snapshots                 │ │
│  │                                                      │ │
│  │  Encryption: AES-256-GCM                            │ │
│  │  Key: PBKDF2(user-chosen backup passphrase,         │ │
│  │       salt=random 256-bit, iterations≥600000)       │ │
│  │  NOT device-bound — must be restorable on new device│ │
│  └─────────────────────────────────────────────────────┘ │
│       │                                                   │
│       ▼                                                   │
│  Storage destination (user chooses):                      │
│  ┌─────────────────────────────────────────────────────┐ │
│  │  DEFAULT: Local device storage                       │ │
│  │    → Saved to app's local files / Downloads folder   │ │
│  │    → User can copy to USB drive, second device       │ │
│  │                                                      │ │
│  │  OPT-IN: Cloud storage (user's own account)          │ │
│  │    → User exports file, then uploads to their own    │ │
│  │      Dropbox / Google Drive / iCloud / OneDrive      │ │
│  │    → LiquidVote app does NOT connect to cloud APIs   │ │
│  │    → File is already encrypted before export — the   │ │
│  │      cloud provider sees only an opaque binary blob  │ │
│  │                                                      │ │
│  │  WARNING shown to user on cloud opt-in:              │ │
│  │    "Your backup is encrypted with your passphrase.   │ │
│  │     LiquidVote cannot recover your passphrase.       │ │
│  │     Cloud providers may be subject to subpoena."     │ │
│  └─────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│                 RESTORE FLOW                              │
│                                                           │
│  New/replacement device installs LiquidVote app           │
│       │                                                   │
│       ▼                                                   │
│  User taps "Restore from Backup"                          │
│       │                                                   │
│       ▼                                                   │
│  User provides:                                           │
│    1. The .lvbackup file (from local storage / USB /      │
│       cloud download)                                     │
│    2. Backup passphrase                                   │
│       │                                                   │
│       ▼                                                   │
│  App decrypts backup → re-encrypts PII using new          │
│  device's hardware-bound key + user's app PIN              │
│       │                                                   │
│       ▼                                                   │
│  Wallet seed → regenerates all keys                        │
│  VerusID → recovered from chain (VerusID revoke/recover    │
│    if keys compromised, otherwise same keys work)          │
│  PII Vault → restored from backup                          │
│  On-chain data → re-synced from Electrum servers           │
│  Delegation preferences → restored; active delegations     │
│    still live on-chain and don't need restoring             │
└─────────────────────────────────────────────────────────┘
```

**What is NOT in the backup (already on-chain and recoverable):**
- VerusID registration and contentmap (on Verus L1)
- Badge/credential attestation hashes (on Verus L1 via VDXF)
- Delegation graph (on chain + chain-backed PostgreSQL)
- Voting history and results (on voting sub-chains / chain-backed PG)
- Deliberation contributions (on chain-backed PostgreSQL)

**What IS in the backup (device-local PII that would be lost):**
- Wallet seed phrase (without this, VerusID spending authority is lost — requires revoke/recover)
- KYC identity documents (without these, user must re-verify)
- User preferences and app settings
- Geolocation proof data

**Backup scheduling:**
- App prompts user to create initial backup after completing KYC (Level 1 or above)
- App reminds user to update backup after any PII change (new KYC level, key rotation)
- No automatic backup — user must explicitly initiate (prevents silent PII leakage)

> Source: Verus Mobile privacy policy (no personal data stored except locally for authentication); Verus VerusID revoke/recover documentation; PIPEDA compliance requirements for Canadian PII

---

## 2. Delegation Subsystem Design

### 2.1 Topic-Based Delegation Model

**Design:** Per-topic delegation that forms a directed acyclic graph (DAG). Each delegation is a credential cookie.

```
              Environment topic          Education topic
              ─────────────────          ───────────────
  Voter A ──► Delegate X ──► Expert Y    Voter A ──► Delegate Z
  Voter B ──► Delegate X                 Voter B ──► (direct vote)
  Voter C ──► (direct vote)              Voter C ──► Delegate Z
```

### 2.2 Delegation Properties

| Property | Design Choice | Rationale |
|----------|--------------|-----------|
| Transitivity | Yes — delegates can re-delegate | Core liquid democracy feature |
| Revocability | Instant, at any time before vote closes | Voter autonomy |
| Override | Direct vote always overrides delegation | Voter sovereignty |
| Topic granularity | Issue tags map to topic tree | LiquidFeedback's existing issue-area model |
| Cycle detection | Automatic, at delegation time | LiquidFeedback's existing algorithm |
| Depth limit | Configurable (default: 10 hops) | Prevent power concentration |
| Fractional delegation | **TBD** — 50% to A, 50% to B | Potentially violates one-person-one-vote |
| Grace period | 24-hour delegate replacement on breach | Prevents delegation disruption |

### 2.3 Delegation Power Visualization

```
                    ┌──────────────────────────────────┐
                    │    Chord Diagram                 │
                    │                                  │
                    │    Voters around circumference   │
                    │    Chords show delegation flow   │
                    │    Thickness = number of hops    │
                    │    Color = topic area            │
                    │                                  │
                    │    Tooltip: "You are 3 hops      │
                    │     from Expert Y on Environment"│
                    └──────────────────────────────────┘
```
> Source: WS19-22, Aug-Oct 2022

### 2.4 Delegation Reward Economics ("Trickle-Up" Incentives)

> **Whitepaper reference:** [WHITEPAPER.md §9 — Delegation Rewards](WHITEPAPER.md#9-delegation--liquid-representation)

**Origin:** LukaBloomRox proposed (WS53, Jun 2023) that "some of the remaining coins that the user mines but doesn't get to keep would accrue up the delegation chain... the first delegate in the chain would receive a larger piece of the pie (think Amway inverted pyramid scheme in which any new comer has the potential to earn more than the original member), the second delegate would receive a smaller piece of the pie, and so on up the chain."

A second formulation (#💬︱general-chat, Feb 2025): "have some of the value generated by stakers and miners be siphoned off and trickle up liquid delegation chains (with a little going to a treasury to pay for gas) so the more active you are, the more value concentrates towards you."

#### 2.4.1 Design: Delegation Reward Pool Within the Staker Share

The 80/15/5 chain-level split (§8.6) is unchanged. The delegation reward pool is carved from **within** the 80% staker share — it is a redistribution among stakers, not a new allocation:

```
BLOCK REWARD DISTRIBUTION (per chain):

  Total block reward: 10 units
    │
    ├── 15% → LiquidVote operating fund         (1.5 units)
    ├──  5% → Content creator fund               (0.5 units)
    └── 80% → Staker pool                        (8.0 units)
               │
               ├── For voters who DO NOT delegate:
               │     100% of their staker share kept
               │
               └── For voters who DO delegate:
                     75% of their staker share kept
                     25% → Delegation Reward Pool
                            │
                            ├── Flows UP the delegation chain
                            │   with geometric decay (half-life = 1 hop)
                            │
                            └── Undistributed remainder → chain treasury
```

**Key principle:** Voters who vote directly keep 100% of their staker rewards. The delegation pool is funded ONLY from stakers who choose to delegate. This makes delegation a conscious trade-off: convenience (someone votes on your behalf) costs a modest share of your staking income.

#### 2.4.2 The Degradation Function

Rewards flow up the delegation chain with **geometric decay** — each hop halves the amount:

```
DELEGATION CHAIN: Voter V → D₁ → D₂ → D₃ → ... → Dₙ

  Let P = 25% of V's staking reward (the delegation pool)

  D₁ receives: P × (1/2)¹ = P/2      (12.5% of V's total staking reward)
  D₂ receives: P × (1/2)² = P/4      ( 6.25% of V's total staking reward)
  D₃ receives: P × (1/2)³ = P/8      ( 3.125%)
  D₄ receives: P × (1/2)⁴ = P/16     ( 1.5625%)
  ...
  Dₙ receives: P × (1/2)ⁿ

  Total distributed (depth 10): P × (1 - 2⁻¹⁰) = 99.9% of P
  Undistributed remainder → chain treasury (negligible at depth 10)

  DEGRADATION FUNCTION:
    R(n) = P × 2⁻ⁿ     where n = hop distance from the delegating voter

  PROPERTIES:
  • The FIRST delegate (closest to the voter) earns the most
  • "Inverted pyramid" — being the direct, trusted delegate is most rewarding
  • Mega-delegates at the END of long chains earn very little per delegation
  • Private data: reward flows are computed from public delegation graphs,
    NOT from ballot content (compatible with secret ballot)
```

**Why geometric decay?** Three alternatives were considered:

| Function | Formula | D₁ gets | D₅ gets | Problem |
|----------|---------|---------|---------|---------|
| Flat split | P/depth | P/10 | P/10 | No incentive to be direct delegate |
| Linear decay | P × (depth - n + 1)/Σ | P × 10/55 | P × 6/55 | Weak differentiation |
| Inverse-square | P/n² | P | P/25 | D₁ gets 100%, D₂ gets 25% — too steep |
| **Geometric (1/2)** | **P × 2⁻ⁿ** | **P/2** | **P/32** | **Balanced: strong direct incentive, meaningful mid-chain** |

Geometric decay at base 1/2 provides the best balance: D₁ earns 16× what D₅ earns, creating strong incentive to be the direct delegate while still providing meaningful (if diminishing) rewards further up the chain.

#### 2.4.3 Quantified Delegate Earnings: "Lightweight Running for Office"

**Scenario:** A riding chain with 5,000 stakers, 20,160 blocks, 10 units/block.

```
BASE NUMBERS:
  Total staker pool:  20,160 × 10 × 0.80 = 161,280 native units
  Per-staker share:   161,280 / 5,000 = 32.256 units (per referendum)

DELEGATION REWARD PER DELEGATOR:
  Delegation pool (25% of staker share): 32.256 × 0.25 = 8.064 units
  D₁ receives per delegator: 8.064 × 0.5 = 4.032 units

DELEGATE EARNINGS BY DELEGATION COUNT (as D₁):
  ┌────────────────┬────────────────┬──────────┬────────────────────────┐
  │ Delegations    │ Delegation     │ Total    │ Equivalent             │
  │ Accumulated    │ Income (units) │ Earnings │                        │
  ├────────────────┼────────────────┼──────────┼────────────────────────┤
  │ 10             │ 40             │ ~64      │ 2× a regular voter     │
  │ 50             │ 202            │ ~226     │ 7× — neighbourhod rep  │
  │ 200            │ 806            │ ~830     │ 26× — community leader │
  │ 500            │ 2,016          │ ~2,040   │ 63× — local influencer │
  │ 2,000          │ 8,064          │ ~8,088   │ 250× — riding figure   │
  │ 5,000 (all)    │ 20,160         │ ~20,184  │ 625× — full delegation │
  └────────────────┴────────────────┴──────────┴────────────────────────┘

  Note: "Total Earnings" = own staking (24.192 units, assuming they also
  delegate) + delegation income. A voter who votes directly earns 32.256.

CROSS-CHAIN EARNINGS (national referendum, 339 chains):
  A climate scientist delegated to by 200 voters on 10 riding chains:
    10 chains × 806 units = 8,060 units + own staking
    At $0.10/unit: ~$806 per referendum
    At $1.00/unit: ~$8,060 per referendum
    At 4 referendums/year: ~$3,200–$32,000/year

  A national figure delegated to by 2,000 voters across 50 chains:
    50 chains × variable, assume average 100 delegations/chain
    50 × 403 = 20,150 units + own staking
    At $1.00/unit: ~$20,000 per referendum → ~$80,000/year, 4 events
```

**Interpretation:** Delegation accumulation creates a financial incentive roughly proportional to one's civic influence — a "lightweight version of running for office" where earning delegations replaces campaigning for votes. The amounts are meaningful enough to reward active civic engagement but modest enough (relative to actual political salaries) to avoid corrupting the process.

> Source: #📝︱working-session-notes, LukaBloomRox, Jun 2023; #💬︱general-chat, LukaBloomRox, Feb 2025; Google Votes "lightweight campaign" concept (#⬜︱macro-ideas, Jan 2023)

#### 2.4.4 Incentive Alignment and Perverse Incentive Safeguards

| Risk | Mitigation |
|------|-----------|
| **Vote-buying via delegation rewards** | Rewards flow automatically from protocol math — no side-channel payments possible. The reward IS the incentive; there's nothing extra to offer. |
| **Sock puppet delegation farming** | VerusID prevents sybil attacks (one person = one identity). Credential cookies link to real-world qualification. |
| **Mega-delegate power + wealth concentration** | Radioactive decay (§2.2) erodes inactive delegates. Concentration dashboard makes accumulation visible. Geometric decay ensures distant delegates earn little per delegation. |
| **Delegates optimizing for rewards over representation** | Delegate accountability (DEL-006) makes voting records public. Instant recall (DEL-004) lets delegators withdraw. Quarterly mandatory personal vote prevents total passivity. |
| **Delegation rewards conflicting with secret ballot** | Delegation relationships are public (by design — you chose this delegate). Ballot content is secret. Rewards are computed from the public delegation graph, NOT from how the delegate voted. |

---

## 3. Deliberation Subsystem Design

### 3.1 LiquidFeedback Initiative Model (Retained)

LiquidFeedback's core deliberation model is preserved:

1. **Issue** — a matter requiring a decision
2. **Initiative** — a proposed solution (multiple per issue)
3. **Suggestion** — community feedback on an initiative
4. **Opinion** — formal agreement/disagreement on a suggestion
5. **Supporter** — member backing an initiative

**Key extension:** Issues are tagged with jurisdiction and topic, enabling geographic and subject-matter scoping.

### 3.2 Phase Timing Configuration

```yaml
# Example: Federal Policy Deliberation
deliberation_policy:
  name: "Federal Policy"
  phases:
    discussion:
      duration_days: 30
      extensions:
        - condition: "new_initiative_in_last_7_days"
          extend_days: 14
    verification:
      duration_days: 7
    voting:
      duration_days: 7
      ballot_type: "secret"  # ZK-backed
    result:
      publication: "immediate"
      appeal_window_days: 3

# Example: Local Community Poll
deliberation_policy:
  name: "Quick Poll"
  phases:
    discussion:
      duration_days: 3
    verification:
      duration_days: 1
    voting:
      duration_days: 3
      ballot_type: "open"
    result:
      publication: "immediate"
```

### 3.3 Democratic Revision Control ("GitHub Mode")

**Concept from LiquidFeedback:** Allow collaborative editing of legislation text with version control, similar to Git pull requests.

```
Initiative v1 ──► Draft suggestion ──► Author accepts ──► Initiative v2
                                   └──► Author rejects (with rationale)
```

This extends to courseware: learning materials are authored in Markdown/Sphinx RST and version-controlled, enabling community review via the same deliberation process.
> Source: #🧠︱learn, Jul 2022; WS12

---

## 4. Voting Subsystem Design

### 4.1 Schulze Method Implementation (Retained from LF)

LiquidFeedback's Schulze beatpath method is preserved as the primary voting algorithm:

1. Voters rank all competing initiatives
2. Pairwise comparison matrix constructed
3. Beatpath (strongest path) calculated between all pairs
4. Winner: initiative that beats all others via strongest paths
5. Ties broken by initiative support threshold

### 4.2 ZK Secret Ballot Protocol (New)

```
BALLOT SUBMISSION PROTOCOL:

1. Voter constructs proof:
   ZK_PROOF = prove(
     public_inputs: {
       election_id,
       jurisdiction_hash,
       ballot_commitment   // hash of vote choices
     },
     private_inputs: {
       verus_id,
       credential_set,     // badges proving eligibility
       vote_choices         // ranked preferences
     },
     circuit: ELIGIBILITY_CIRCUIT
   )

2. Voter submits to Verus sub-chain:
   TX = {
     type: "ZK_BALLOT",
     proof: ZK_PROOF,
     ballot_commitment: hash(vote_choices),
     encrypted_choices: encrypt(vote_choices, ELECTION_KEY)
   }

3. After voting period ends:
   - Election key shares combined (threshold decryption)
   - Encrypted choices decrypted
   - Schulze method applied to decrypted ballots
   - Result published with proof of correct computation
```

### 4.3 Decoy Ballot (Anti-Coercion) — TBD

**Concept:** A voter under coercion can submit a "decoy ballot" that appears valid to the coercer but is invalidated by the system. The real ballot is submitted separately.

```
Voter submits:
  Real ballot   → counted (ZK proof with real credential)
  Decoy ballot  → looks valid but uses "coercion flag" in circuit
                   System silently discards but provides fake receipt

Design status: CONCEPTUAL — requires further ZK circuit design
```
> Source: #🧐︱research, LukaBloomRox, citing Estonian digital voting research

### 4.4 PBaaS Voting Chain Lifecycle Design

Each LiquidVote election/referendum runs on one or more dedicated Verus PBaaS chains. This section specifies the lifecycle of a single voting chain. For national-scale referendums requiring multiple parallel chains with result aggregation, see §4.5.

#### 4.4.1 Chain Launch

```
TRIGGER: LiquidFeedback issue enters VOTING phase
ACTION:  LiquidVote orchestrator calls verusd RPC to define and launch PBaaS chain

verus -chain=LiquidVote definecurrency '{
  "name":         "FedRef-2027-C42",
  "parent":       "LiquidVote",
  "launchsystemid": "LiquidVote",
  "options":      264,                    // PBaaS + transient flags
  "blocktime":    60,                     // 1-minute blocks
  "endblock":     20160,                  // 14-day lifespan
  "currencies":   ["VRSC"],               // accepted reserve currency
  "preallocations": [],                   // no pre-allocations
  "notarizationreward": 0.0001,           // incentive for notarizers
  "proofprotocol": 2                      // Verus proof protocol
}'

COST: 10,000 VRSC (5,000 → LiquidVote miners/stakers; 5,000 → new chain's initial block rewards)
```

#### 4.4.2 Voter Onboarding to Chain

```
                    ┌──────────────────────────────────┐
                    │   LiquidVote Mobile/Web App       │
                    └─────────┬────────────────────────┘
                              │
                    1. App detects VOTING phase active
                    2. App connects to voting chain RPC endpoint
                    3. Voter's VerusID recognized across chains (L1 identity)
                    4. App requests micro-grant from Voter Gas Faucet
                    5. Faucet sends ~0.01 native units to voter's on-chain address
                    6. App auto-stakes voter's balance (earns chain rewards)
                              │
                    ┌─────────▼────────────────────────┐
                    │  Voting Chain: FedRef-2027-C42     │
                    │                                    │
                    │  Voter is now:                      │
                    │    ✓ Authenticated (VerusID)        │
                    │    ✓ Gas-funded (faucet micro-grant)│
                    │    ✓ Staking (securing chain)       │
                    │    ✓ Ready to submit ZK ballot      │
                    └────────────────────────────────────┘
```

**Voter Gas Faucet:** The voter never holds or purchases cryptocurrency. When a verified voter connects to their riding chain, the LiquidVote backend automatically sends a micro-grant (~0.01 native units) from the operating fund's Voter Gas Faucet. At 0.0001 per transaction fee, this is enough for 100+ transactions — far more than any voter needs during a 14-day voting period. The entire flow is invisible to the user (see §8.9 for the full economic model).

**Auto-staking via non-custodial pool:** The mobile app delegates the voter's balance to a non-custodial staking pool operated by LiquidVote infrastructure nodes (see §1.4.1). The voter retains spending authority via their VerusID keys; the infrastructure nodes provide the full-node staking service. Voters earn PoS rewards in the chain's native currency, which quickly exceed the initial faucet grant. These rewards can be converted to VRSC via protocol-level atomic conversion. The voter sees none of this — the app presents a clean civic interface, not a crypto wallet.

#### 4.4.3 Ballot Recording

Each ballot is recorded as a ZK transaction on the voting chain (see §4.2):

```sql
-- Pseudocode for ballot → chain → database flow

-- Step 1: ZK ballot submitted to voting chain
SUBMIT_TX(voting_chain, {
    type:       "ZK_BALLOT",
    proof:      zk_proof,              -- proves eligibility without revealing identity
    commitment: hash(ranked_choices),  -- ballot commitment
    encrypted:  encrypt(ranked_choices, ELECTION_KEY)
})

-- Step 2: Chain records ballot in block (validated by voter-stakers)
-- Step 3: Block notarized to LiquidVote chain periodically
```

#### 4.4.4 Result Computation and Archival

```
TRIGGER: Voting chain reaches end_block (or voting period timer expires)

SEQUENCE:
  1. FREEZE         — No new ballots accepted after end_block
  2. DECRYPT        — Threshold key holders combine shares to decrypt ballots
  3. COMPUTE        — Schulze beatpath method applied to decrypted ranked choices
  4. PUBLISH        — Result published to:
                       a. Voting chain (final block)
                       b. LiquidVote chain (result transaction)
                       c. Distributed PostgreSQL (queryable archive)
                      d. Public API (real-time results page)
  5. ARCHIVE        — Full chain data exported to database:
                       - All ballot transactions (still encrypted)
                       - All block headers
                       - All notarizations
                       - Schulze computation proof
  6. NOTARIZE       — Final 32-byte proof point posted to LiquidVote chain
  6a. SWEEP (TBD)   — If chain currency has recoverable value (e.g. VRSC),
                       sweep remaining balances (treasury, unclaimed staking
                       rewards) back to parent chain before abandonment.
                       Whether this step is needed depends on the currency
                       configuration decision — see §8.7.2a.
  7. ABANDON        — Voting chain nodes stop running; chain data can be deleted locally
```

#### 4.4.5 Post-Abandonment Verification

```
ANY CITIZEN, AT ANY FUTURE TIME:
  │
  ├── Has: 32-byte proof point (on LiquidVote chain, permanently)
  ├── Has: Archived database (replicated across distributed PostgreSQL nodes)
  │
  └── Can verify:
        1. Database contents match the proof point (Merkle proof verification)
        2. Their personal ballot was included (ZK receipt matching)
        3. Schulze computation was correct (recompute from archived ballots)
        4. No ballots were added/removed after voting period (block integrity)
        5. Total ballot count matches registered voter participation
```

> *"Chain doesn't have to survive, database can be archived store of all data, proof points allow the database to contain provable data. Data stores actual data, proof point, without having the blockchain continue its life, could abandon chain, use DB and proof point."*
> — Mike Toutonghi via LukaBloomRox, #Verus channel, April 2023

#### 4.4.6 Chain Cost Model

| Item | Cost | Recipient | Frequency |
|------|------|-----------|-----------|
| PBaaS chain launch | 10,000 VRSC | 50% LiquidVote miners, 50% new chain miners | Per election |
| Ballot transaction fees | 0.0001 VRSC per ballot | Voting chain miners/stakers (the voters) | Per ballot |
| Notarization rewards | Configurable | LiquidVote miners/stakers | Per notarization |
| Database archival | Infrastructure cost | LiquidVote node operators | Per election |

**Self-sustainability:** Voters who stake on the voting chain earn block rewards in the chain's native currency. The aggregate mining/staking reward from mobile app users across all chains feeds the LiquidVote operating fund (see §8 Self-Funding Model).

#### 4.4.7 Single-Chain Capacity Envelope

```
A SINGLE PBaaS CHAIN:
  - Throughput: 75–800 TPS (depending on block time and configuration)
  - 12-hour window at 75 TPS  = 3,240,000 transactions
  - 12-hour window at 800 TPS = 34,560,000 transactions

SUITABLE FOR:
  - Municipal votes (≤ 1M voters)     → single chain is sufficient
  - Riding-level votes (~100K voters) → single chain is massive overkill
  - Provincial votes (≤ 5M voters)    → single chain is likely sufficient

NOT SUFFICIENT FOR:
  - National referendum (30M voters in 12 hours)
    → Even at 800 TPS, headroom is thin and single-point-of-failure risk
    → See §4.5 Multi-Chain Referendum Architecture
```

---

### 4.5 Multi-Chain Referendum Architecture

A single PBaaS chain cannot reliably serve a national referendum (30M voters, 12-hour window) with acceptable headroom and fault tolerance. This section specifies a **riding-sharded, tally-aggregated** design that uses Verus's native PBaaS parallelism and cross-chain communication to break the problem into hundreds of manageable pieces.

#### 4.5.1 Design Principles

| Principle | Rationale |
|-----------|----------|
| **Shard by riding** | Canada's 338 federal electoral districts are the natural unit — each has ~80–110K voters, well within a single chain's capacity |
| **Dedicated tally chain** | A single aggregation point that collects shard results and computes the national outcome |
| **Cross-chain result posting** | Each riding chain posts its result to the tally chain using Verus `sendcurrency` cross-chain transactions |
| **Additive decomposition** | For Schulze ranked-choice voting, pairwise preference matrices are additively decomposable — sum shard matrices to get the national matrix |
| **Voter-staker security** | Each riding's voters stake and secure their own chain — the electorate literally *is* the consensus |
| **Merge mining** | Up to 22 PBaaS chains can be merge-mined per PoW miner without splitting hash power; ~16 miners cover all 338 chains |
| **Notarization rollup** | Riding chains → tally chain → LiquidVote chain → Verus main chain |

#### 4.5.2 Chain Topology

```
LiquidVote Chain (persistent)
  │
  ├── FedRef-2027-Tally (tally chain — aggregation only, low TPS requirement)
  │     │
  │     ├── FedRef-2027-R001 (Avalon, NL — ~80K voters)
  │     ├── FedRef-2027-R002 (Bonavista—Burin—Trinity — ~75K voters)
  │     ├── FedRef-2027-R003 (Coast of Bays—Central—Notre Dame — ~70K voters)
  │     ├── ...  (338 riding chains total)
  │     └── FedRef-2027-R338 (Yukon — ~25K voters)
  │
  └── [Provincial chains, municipal chains, etc.]
```

**Why ridings, not provinces?**
- Ontario alone has ~10M eligible voters — a provincial chain would face the same single-chain bottleneck
- Ridings align with existing Elections Canada infrastructure and voter rolls
- Each riding chain is trivially small (~100K ballots on a chain capable of millions)
- Maximum fault isolation: a problem on one riding chain affects zero others

#### 4.5.3 Orchestration Sequence

```
PHASE 1: LAUNCH (T-7 days)
───────────────────────
  LiquidVote Orchestrator (running on LiquidVote chain):

  1. Launch tally chain:
     verus -chain=LiquidVote definecurrency '{
       "name":       "FedRef-2027-Tally",
       "parent":     "LiquidVote",
       "options":    264,              // PBaaS + transient
       "blocktime":  60,
       "endblock":   30240,            // 21-day lifespan
       "currencies": ["VRSC"]
     }'

  2. Launch 338 riding chains (batch script):
     FOR riding_id IN 001..338:
       verus -chain=LiquidVote definecurrency '{
         "name":       "FedRef-2027-R{riding_id}",
         "parent":     "LiquidVote",
         "options":    264,
         "blocktime":  60,
         "endblock":   20160,          // 14-day lifespan
         "currencies": ["VRSC"]
       }'

  3. Publish chain roster to LiquidVote chain:
     - Map: riding_id → chain_name → RPC endpoint
     - Voter routing table: VerusID jurisdiction → riding chain

  COST: 339 chains × 10,000 VRSC = 3,390,000 VRSC
  (offset by block rewards earned by voter-stakers across all chains)


PHASE 2: VOTING (Days 1–14)
───────────────────────
  Voter opens LiquidVote app:

  1. App reads voter's VerusID jurisdiction claim
  2. App looks up riding chain from roster
  3. App connects to riding chain RPC endpoint
  4. Voter stakes on riding chain (auto-enabled, earns rewards)
  5. Voter submits ZK ballot to riding chain (see §4.2)

  ┌────────────────────────────────────────┐
  │  338 parallel chains, fully independent    │
  │                                            │
  │  R001: [ballot][ballot][ballot]...          │
  │  R002: [ballot][ballot]...                  │
  │  ...                                       │
  │  R338: [ballot][ballot][ballot][ballot]...  │
  │                                            │
  │  Each chain: own bandwidth, own stakers,   │
  │  own ZK ballots, zero cross-chain deps     │
  └────────────────────────────────────────┘


PHASE 3: RESULT ROLLUP (Day 14–15)
─────────────────────────────────────
  Each riding chain (in parallel):

  1. FREEZE    — No new ballots after end_block
  2. DECRYPT   — Threshold key holders combine shares
  3. COMPUTE   — Local result (see §4.5.4 for Schulze aggregation)
  4. POST      — Cross-chain transaction to tally chain:

     verus -chain=FedRef-2027-R001 sendcurrency '*' '[
       {
         "address":    "FedRef-2027-Tally@",
         "currency":   "FedRef-2027-Tally",
         "amount":     0.0001,
         "memo":       "<riding_result_payload>"
       }
     ]'

     Payload (JSON in memo field or OP_RETURN):
     {
       "riding":     "001",
       "type":       "schulze_matrix" | "simple_tally",
       "voters":     82451,
       "turnout":    0.74,
       "data":       <pairwise_matrix_or_vote_counts>,
       "proof":      "<ZK_proof_of_correct_computation>"
     }

  Tally chain:

  5. COLLECT   — Receives 338 riding result transactions
  6. VERIFY    — Validates each result's ZK computation proof
  7. AGGREGATE — Sums pairwise matrices (Schulze) or vote counts (simple)
  8. PUBLISH   — Final national result to:
                  a. Tally chain (final block)
                  b. LiquidVote chain (result transaction)
                  c. Distributed PostgreSQL (queryable archive)
                  d. Public API (real-time results page)
  9. NOTARIZE  — Tally chain notarized to LiquidVote → Verus main chain
  10. ABANDON  — All 339 chains abandoned; data archived
```

#### 4.5.4 Schulze Result Aggregation Across Shards

The Schulze method uses **pairwise preference matrices**: for $k$ candidates, a $k \times k$ matrix $d$ where $d[i][j]$ = number of voters who prefer candidate $i$ over candidate $j$.

**Key mathematical property:** Pairwise preference matrices are **additively decomposable.**

```
Given n shards with local matrices d_1, d_2, ... d_n:

  National matrix D[i][j] = d_1[i][j] + d_2[i][j] + ... + d_n[i][j]

This produces the IDENTICAL result to computing from all ballots on one chain.
Proof: each d[i][j] is a count; counts are additive; QED.
```

**Protocol:**

```
1. Each riding chain computes its local k×k pairwise matrix from decrypted ballots
2. Each riding posts its matrix to the tally chain (338 transactions)
3. Tally chain sums all 338 matrices element-by-element
4. Tally chain applies Schulze beatpath algorithm to the summed matrix
5. Result: nationally correct Schulze ranking

For simple yes/no referendums:
  • Each riding posts (yes_count, no_count, spoiled_count)
  • Tally chain sums all counts
  • Trivially correct
```

**Verification:** Any citizen can independently:
- Download all 338 riding matrices from the archived tally chain
- Verify each riding's matrix against its ZK computation proof
- Sum the matrices themselves
- Apply Schulze and confirm the published result matches

#### 4.5.5 Cost Model

| Item | Cost | Scale | Notes |
|------|------|-------|-------|
| Chain launches (339) | 3,390,000 VRSC | Per referendum | ~50% returned as block rewards to voter-stakers |
| Ballot tx fees | 0.0001 VRSC × 30M | Per referendum | ~3,000 VRSC total, paid by platform |
| Cross-chain result txs | 0.0001 VRSC × 338 | Per referendum | Negligible |
| Notarization rewards | Configurable | Per notarization | Incentivizes decentralized notarizers |
| **Total estimated** | **~3,393,000 VRSC** | **Per national referendum** | **Net cost after staking rewards is significantly lower** |

**Cost comparison:** Canada's 2021 federal election cost $610M CAD. At current VRSC prices, even the gross chain launch cost is orders of magnitude cheaper.

#### 4.5.6 Adaptive Sharding Tiers

Not every vote requires 338 chains. The orchestrator selects the sharding tier based on projected voter volume:

```
TIER 0: SINGLE CHAIN
  • Scope: Municipal votes, riding associations, community polls
  • Projected voters: < 500,000
  • Chains: 1 voting chain
  • Cost: 10,000 VRSC

TIER 1: PROVINCIAL SHARDING
  • Scope: Provincial elections, large municipal referendums
  • Projected voters: 500K – 5M
  • Chains: 1 per province/territory involved + 1 tally = 2–14 chains
  • Cost: 20,000 – 140,000 VRSC

TIER 2: RIDING SHARDING
  • Scope: National referendums, federal elections
  • Projected voters: 5M – 30M+
  • Chains: 338 riding chains + 1 tally = 339 chains
  • Cost: 3,390,000 VRSC

TIER 3: SUB-RIDING SHARDING (future)
  • Scope: Global-scale votes, 100M+ voters
  • Chains: Sub-divide ridings by polling division
  • Chains: 1,000+ parallel chains
  • Feasibility: Unlimited PBaaS chains; constrained only by orchestration complexity
```

#### 4.5.7 Fault Tolerance

| Failure Scenario | Impact | Recovery |
|-----------------|--------|----------|
| One riding chain goes down | Only that riding's voters affected | Riding chain re-launched; voting period extended for affected riding |
| Tally chain goes down | Result aggregation delayed | Re-launch tally chain; riding results are already archived on each riding chain |
| Network partition splits one riding | Riding chain forks temporarily | Verus PoW+PoS consensus resolves fork; notarization anchors canonical chain |
| Byzantine riding chain operator | Could censor ballots | Voters detect missing ballots via ZK receipts; riding chain re-launched with honest operators |
| Cross-chain tx fails | Riding result not received by tally | Retry; cross-chain txs are eventually consistent via notarization |

> *"Rather than thinking of Verus as a single blockchain, it is more appropriate to think of it as a blockchain-based system, one that is rooted in a primary value chain."*
> — Verus Vision Paper, §3.1

---

## 5. Learning & Gamification Subsystem Design

### 5.1 Progressive Qualification Tree

```
Level 0: OBSERVER
  └─ Complete: Create account, verify email
  └─ Unlocks: View issues, participate in open polls

Level 1: CITIZEN
  └─ Complete: "How Democracy Works" (5 modules)
  └─ Unlocks: Deliberation, delegation, all polls

Level 2: TOPIC LEARNER
  └─ Complete: Topic-specific course (e.g., "Environmental Policy 101")
  └─ Unlocks: Qualify as delegate in that topic

Level 3: TOPIC EXPERT
  └─ Complete: Advanced course + community endorsement
  └─ Unlocks: Can author courses, serve as credential issuer

Level 4: GOVERNANCE CONTRIBUTOR
  └─ Complete: "Platform Governance" course + X months active
  └─ Unlocks: Can propose constitutional changes to LiquidVote itself
```
> Source: #🧠︱learn, Jul 2022; WS12

### 5.2 Courseware Architecture

```
courseware/
├── fundamentals/
│   ├── how-democracy-works/
│   │   ├── module-01-what-is-democracy.md
│   │   ├── module-02-liquid-democracy.md
│   │   ├── module-03-delegation.md
│   │   ├── quiz-fundamentals.yaml
│   │   └── media/
│   │       ├── video-01-script.md    → Synthesia/HeyGen renders
│   │       └── infographic-01.svg
│   └── how-liquidvote-works/
│       └── ...
├── topics/
│   ├── environmental-policy/
│   ├── healthcare/
│   ├── education/
│   └── ...
└── governance/
    └── platform-governance/
```

**Authoring pipeline:**
1. Community writes content in Markdown
2. Content goes through LiquidFeedback deliberation for approval
3. Approved content → AI video pipeline (Synthesia/HeyGen)
4. Videos hosted on decentralized CDN or YouTube backup
5. Quiz definitions in YAML with configurable passing thresholds

### 5.3 Badge Issuance Flow

```
User completes course
   │
   ▼
Quiz engine grades assessment
   │
   ├─ Score ≥ threshold
   │     │
   │     ▼
   │   Issue W3C Verifiable Credential
   │   Attach to VerusID on-chain
   │   Badge visible in user profile
   │   Delegation eligibility updated
   │
   └─ Score < threshold
         │
         ▼
       Feedback + retry option (cooldown period)
```

---

## 6. Shadow Parliament Subsystem Design

### 6.1 Bill Federation Architecture

```
┌────────────────────────────┐
│  Government Bill Sources   │
│                            │
│  Federal: parl.ca API/RSS  │
│  Provincial: per-province  │
│  Municipal: per-city       │
└─────────────┬──────────────┘
              │
              ▼
┌────────────────────────────┐
│  Bill Ingestion Service    │
│                            │
│  • Scrape/poll for new     │
│    bills at configurable   │
│    interval                │
│  • Parse bill metadata     │
│    (title, sponsor, date,  │
│     jurisdiction, topic)   │
│  • Auto-tag by topic area  │
│  • Create LF initiative    │
│    mirroring the bill      │
└─────────────┬──────────────┘
              │
              ▼
┌────────────────────────────┐
│  LiquidVote Deliberation   │
│                            │
│  Bill appears as an issue  │
│  Citizens discuss, propose │
│  amendments, rank-vote     │
│  Result = "citizen signal" │
│  shared with elected reps  │
└────────────────────────────┘
```

### 6.2 Jurisdiction Scoping

| Level | Example | Source Bills |
|-------|---------|-------------|
| Federal | Canada | House of Commons, Senate |
| Provincial | Ontario, Alberta, BC... | Provincial legislatures |
| Municipal | Ottawa, Calgary, Toronto... | City councils |
| Community | Neighborhood associations | Local motions |

Bills are automatically presented to users based on their registered jurisdictions. Federal bills visible to all; provincial to province residents; municipal to municipal residents.
> Source: WS18, Aug 2022; #🧑‍🤝‍🧑︱governance

---

## 7. Database Layer Design

### 7.0 Architectural Principle: All Data On-Chain

**No data shall exist off-chain.** The distributed PostgreSQL layer uses Verus fractal blockchains as its storage layer, ensuring long-term recoverability and distributed archival. LiquidFeedback is built on SQL domain-specific language, and its schema maps onto this chain-backed storage. However, some LiquidFeedback tables map directly to Verus chain primitives and MUST be retired when Verus is the storage layer, because Verus natively implements these functions at the protocol level:

```
LIQUIDFEEDBACK TABLE RETIREMENT (when Verus is storage layer):

  RETIRED (replaced by Verus chain primitives):
  ┌────────────────────┬──────────────────────────────────────────────┐
  │ LF Table           │ Verus Replacement                            │
  ├────────────────────┼──────────────────────────────────────────────┤
  │ member             │ VerusID (L1 identity primitive)              │
  │ vote               │ Verus on-chain voting transactions (ZK or   │
  │                    │ open ballot, stored on ephemeral chain)      │
  │ battle             │ Verus on-chain Schulze beatpath results      │
  │ direct_voter       │ Verus chain voter registration transactions  │
  │ delegating_voter   │ Verus chain delegation+vote records          │
  └────────────────────┴──────────────────────────────────────────────┘

  RETAINED (stored in chain-backed distributed PostgreSQL):
  ┌────────────────────┬──────────────────────────────────────────────┐
  │ LF Table           │ Reason                                       │
  ├────────────────────┼──────────────────────────────────────────────┤
  │ unit / area        │ Complex relational hierarchy (extended as    │
  │                    │ lv_jurisdiction); queryable via SQL           │
  │ issue              │ Rich metadata, phased lifecycle management   │
  │ initiative         │ Linked to issues, suggestions, opinions      │
  │ suggestion         │ Free-text content, versioned                 │
  │ opinion            │ Relational signals on suggestions            │
  │ delegation         │ Complex transitive graph (queryable for      │
  │                    │ visualization); Verus chain records the      │
  │                    │ authoritative delegation, PG stores the      │
  │                    │ queryable replica                            │
  └────────────────────┴──────────────────────────────────────────────┘

  PRINCIPLE: Verus IS the voting storage layer. The distributed
  PostgreSQL backed by Verus fractal chains IS the deliberation
  storage layer. These are two distinct mechanisms:
    1. Verus native: identity, voting, delegation authority
    2. Chain-backed PG: deliberation content, initiatives, metadata
  Both are on-chain. No data exists off-chain.
```

### 7.1 LiquidFeedback Schema Extension

LiquidFeedback's core schema (tables: `member`, `unit`, `area`, `issue`, `initiative`, `suggestion`, `opinion`, `delegation`, `direct_voter`, `delegating_voter`, `vote`, `battle`) is preserved at the SQL interface level for LiquidFeedback compatibility, but tables marked as "retired" above are backed by Verus chain primitives rather than PostgreSQL storage. The SQL interface provides a compatibility view over the chain data. Extensions:

```sql
-- Jurisdiction hierarchy (replaces/extends LF's unit/area)
CREATE TABLE lv_jurisdiction (
    id SERIAL PRIMARY KEY,
    parent_id INTEGER REFERENCES lv_jurisdiction(id),
    level TEXT CHECK (level IN ('federal', 'provincial', 'municipal', 'community')),
    name TEXT NOT NULL,
    geofence GEOMETRY,  -- PostGIS polygon
    verus_subchain_id TEXT,  -- PBaaS chain for this jurisdiction
    UNIQUE (level, name)
);

-- Credential/badge definitions
CREATE TABLE lv_credential_type (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    topic_area TEXT,
    level INTEGER,
    course_id INTEGER REFERENCES lv_course(id),
    issuer_verus_id TEXT NOT NULL,
    schema_json JSONB  -- W3C VC schema
);

-- Course catalog
CREATE TABLE lv_course (
    id SERIAL PRIMARY KEY,
    slug TEXT UNIQUE NOT NULL,
    title TEXT NOT NULL,
    description TEXT,
    topic_area TEXT,
    level INTEGER,
    passing_threshold DECIMAL(3,2) DEFAULT 0.70,
    content_hash TEXT,  -- git commit hash of courseware
    created_at TIMESTAMP DEFAULT now()
);

-- User course progress
CREATE TABLE lv_course_progress (
    member_id INTEGER REFERENCES member(id),
    course_id INTEGER REFERENCES lv_course(id),
    status TEXT CHECK (status IN ('enrolled', 'in_progress', 'completed', 'failed')),
    score DECIMAL(3,2),
    completed_at TIMESTAMP,
    credential_issued BOOLEAN DEFAULT FALSE,
    PRIMARY KEY (member_id, course_id)
);

-- Verus sub-chain registry
CREATE TABLE lv_voting_chain (
    id SERIAL PRIMARY KEY,
    issue_id INTEGER REFERENCES issue(id),
    verus_chain_id TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT now(),
    finalized_at TIMESTAMP,
    proof_point TEXT,  -- 32-byte hash anchored to main chain
    status TEXT CHECK (status IN ('active', 'finalizing', 'archived', 'abandoned'))
);

-- Shadow Parliament bills
CREATE TABLE lv_parliament_bill (
    id SERIAL PRIMARY KEY,
    external_id TEXT NOT NULL,  -- e.g., "C-123" for federal
    jurisdiction_id INTEGER REFERENCES lv_jurisdiction(id),
    title TEXT NOT NULL,
    summary TEXT,
    sponsor TEXT,
    introduced_date DATE,
    source_url TEXT,
    lf_issue_id INTEGER REFERENCES issue(id),  -- corresponding LF issue
    last_sync TIMESTAMP DEFAULT now()
);

-- Delegation cookies (per-topic verifiable credentials)
CREATE TABLE lv_delegation_cookie (
    id SERIAL PRIMARY KEY,
    delegator_verus_id TEXT NOT NULL,
    delegate_verus_id TEXT NOT NULL,
    topic_area TEXT NOT NULL,
    credential_json JSONB,  -- W3C VC
    created_at TIMESTAMP DEFAULT now(),
    revoked_at TIMESTAMP,
    active BOOLEAN GENERATED ALWAYS AS (revoked_at IS NULL) STORED
);
```

### 7.2 WLC Consensus Layer Design

```
Node A (PostgreSQL)                 Node B (PostgreSQL)
┌───────────────────┐               ┌───────────────────┐
│   LF + LV tables  │               │   LF + LV tables  │
│                   │               │                   │
│   SQL-99 Triggers │               │   SQL-99 Triggers │
│   ┌───────────┐   │               │   ┌───────────┐   │
│   │ BEFORE    │   │               │   │ BEFORE    │   │
│   │ INSERT:   │   │               │   │ INSERT:   │   │
│   │ log to    │   │  ◄──WLC──►    │   │ log to    │   │
│   │ consensus │   │   consensus   │   │ consensus │   │
│   │ queue     │   │   messages    │   │ queue     │   │
│   └───────────┘   │               │   └───────────┘   │
└───────────────────┘               └───────────────────┘

WLC Consensus:
  1. Node A writes to local DB → trigger captures the EFFECT (new row state)
  2. Effect broadcast to all peers
  3. Peers apply effect locally
  4. "Any-2" policy: operation committed once 2+ nodes agree on effect hash
  5. DELETE/UPDATE excluded from consensus (WORM data model)
```
> Source: #Database on the Blockchain, Jan 2023; ChainifyDB paper analysis

---

## 8. Node Economics, Infrastructure Requirements & Funding Model

> **Whitepaper reference:** [WHITEPAPER.md §17 — Funding & Sustainability](WHITEPAPER.md#17-funding--sustainability)

This section quantifies the concrete infrastructure needed to run LiquidVote at national scale: how many physical nodes, operated by how many people, in how many homes, at what cost — and how the whole operation pays for itself.

### 8.1 Node Roles and Populations

LiquidVote requires four distinct classes of participants, each with different hardware, uptime, and commitment requirements:

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     LiquidVote Node Taxonomy                            │
│                                                                         │
│  CLASS 1: INFRASTRUCTURE NODES  (24/7, home-hosted)                    │
│  ─────────────────────────────────────────────────────                  │
│  Role:   Full Verus node + PostgreSQL + LiquidVote API + web server    │
│  Mines:  Yes (PoW, merge-mining up to 22 chains simultaneously)        │
│  Stakes: Yes (PoS on LiquidVote chain + any active voting chains)         │
│  Count:  50 minimum → 200 target → 1,000+ at maturity                  │
│  Runs:   Old desktop / NUC / Raspberry Pi 5 / Orange Pi 5              │
│  Cost:   ~$10–20/month (electricity + internet share)                  │
│                                                                         │
│  CLASS 2: DEDICATED MINING DEVICES  (24/7, home plugged-in)            │
│  ─────────────────────────────────────────────────────                  │
│  Role:   VerusHash 2.2 PoW mining only (merge-mines voting chains)     │
│  Mines:  Yes (dedicated — all CPU cores saturated)                     │
│  Stakes: No (no wallet balance needed)                                 │
│  Count:  500–5,000 (CellHasher rigs, old phones, Orange Pi boards)     │
│  Runs:   Old phones (screen/battery removed), SBCs on powered rigs     │
│  Cost:   ~$3–8/month electricity per device                            │
│                                                                         │
│  CLASS 3: VOTER NODES  (transient, during voting period only)          │
│  ──────────────────────────────────────────────                        │
│  Role:   Light client on riding chain during referendum                │
│  Mines:  No                                                            │
│  Stakes: Via non-custodial staking pool (light client cannot stake     │
│          directly — see §1.4.1 TBD #37)                               │
│  Count:  Potentially millions during a national referendum              │
│  Runs:   LiquidVote mobile app (Verus light client / Electrum-mode)   │
│  Cost:   Zero (earns staking rewards via pool)                         │
│                                                                         │
│  CLASS 4: CLOUD SURGE NODES  (temporary, during peak events only)      │
│  ─────────────────────────────────────────────────────                  │
│  Role:   Full node spun up on Digital Ocean / Hetzner for referendum   │
│  Mines:  Optional                                                      │
│  Stakes: Yes                                                           │
│  Count:  10–50 during national referendum, zero otherwise              │
│  Runs:   Cloud VPS                                                     │
│  Cost:   ~$20–50/month per VPS (active only during referendum)         │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 8.2 PoW Coverage: Merge-Mining Arithmetic

Verus's merge-mining capability is the key to making multi-chain referendums feasible with a modest miner population:

```
MERGE-MINING CAPACITY:
  • Each PoW miner can mine up to 22 PBaaS chains simultaneously
  • Hash power is NOT split — the same work secures all 22 chains
  • This is a protocol-level feature, not a pool optimization

NATIONAL REFERENDUM (339 chains):
  ┌──────────────────────────────────────────────────────────┐
  │  339 chains ÷ 22 chains/miner = 15.4 → 16 miners        │
  │  THEORETICAL MINIMUM: 16 PoW miners                      │
  │                                                          │
  │  But: single points of failure are unacceptable.         │
  │                                                          │
  │  3× redundancy: 339 ÷ 22 × 3 =  ~47 miners              │
  │  5× redundancy: 339 ÷ 22 × 5 =  ~78 miners              │
  │  7× redundancy: 339 ÷ 22 × 7 = ~108 miners              │
  │                                                          │
  │  RECOMMENDED: ≥ 100 active PoW miners during referendum  │
  │  (each merge-mining a different 22-chain slice)           │
  └──────────────────────────────────────────────────────────┘

ASSIGNMENT STRATEGY:
  • 339 chains are partitioned into 16 "bands" of ~21 chains each
  • Each PoW miner is assigned one band (≤ 22 chains)
  • With 100 miners, each band has ~6 independent miners providing redundancy
  • Miners rotate bands periodically to prevent collusion
  • Orchestrator publishes band assignments to LiquidVote chain

NORMAL OPERATIONS (no referendum):
  • LiquidVote chain only: 1 chain → any number of miners can merge-mine it
  • Municipal/provincial votes: 1–14 chains → 1 miner could cover all
  • In practice, the same 50–200 infrastructure nodes that run 24/7
    provide PoW coverage for all non-referendum activity
```

### 8.3 PoS Coverage: Voters ARE the Validators

This is the most important architectural insight from the Verus Vision Paper: **on a voting chain, the stakers are the voters themselves.**

> *"For Verus poll applications, validation will default to a form of proof-of-stake (PoS), where all members of the chain are stakers. This is because that security model matches exactly the interests of the majority of voters in having an accurate record."*
> — Verus Vision Paper, §3.1

```
PoW/PoS RATIO PER CHAIN:
  • Verus consensus: strictly alternating blocks — 50% PoW, 50% PoS
  • This is not configurable; it is protocol-level
  • Every other block must be solved by a PoW miner
  • Every other block must be staked by a PoS staker

ON A RIDING CHAIN (e.g., Riding 042 with ~80K registered voters):
  ┌─────────────────────────────────────────────────────────────┐
  │  PoW side: 6–7 merge-miners (from the 100-miner pool)      │
  │            provide PoW blocks for this chain's band         │
  │                                                             │
  │  PoS side: The 80,000 registered voters on this chain       │
  │            ALL have staking enabled by default in the app   │
  │            Even if only 5% are online at any moment:        │
  │            80,000 × 5% = 4,000 concurrent stakers           │
  │                                                             │
  │  Result: Massively over-provisioned PoS security            │
  │          "A 51% attack is called winning the poll"           │
  └─────────────────────────────────────────────────────────────┘

ON THE LiquidVote CHAIN (persistent):
  ┌─────────────────────────────────────────────────────────────┐
  │  PoW side: Any number of infrastructure node miners         │
  │            (merge-mined alongside other chains)             │
  │                                                             │
  │  PoS side: Infrastructure node operators stake VRSC         │
  │            50–200 dedicated stakers running 24/7             │
  │            Additional community members staking via wallet   │
  │                                                             │
  │  Result: LiquidVote chain security scales with community size  │
  └─────────────────────────────────────────────────────────────┘

ON THE TALLY CHAIN (transient, during referendum only):
  ┌─────────────────────────────────────────────────────────────┐
  │  PoW side: Merge-mined (fits in any band — it's 1 chain)   │
  │                                                             │
  │  PoS side: Infrastructure nodes + election officials stake  │
  │            The tally chain handles only 338 result txs      │
  │            Minimal PoS load — even 10 stakers is sufficient │
  └─────────────────────────────────────────────────────────────┘
```

**Key takeaway:** LiquidVote does NOT need to recruit separate "validator" populations. On voting chains, voters validate. On infrastructure chains, node operators validate. The 50/50 PoW/PoS split is handled naturally by merge-miners (PoW) and participants (PoS).

### 8.4 Censorship Resistance: How Many Home Nodes?

> **Whitepaper reference:** [WHITEPAPER.md §15 — Security & Resilience](WHITEPAPER.md#15-security--resilience)

The primary threat model is not a 51% attack — it is **physical seizure or legal compulsion** by a state actor attempting to shut down the network.

#### 8.4.1 Comparable Systems

| Network | Reachable Nodes | Geography | Censorship Resistance |
|---------|----------------|-----------|----------------------|
| Bitcoin | ~17,000 | Global, 100+ countries | Considered unstoppable |
| Ethereum | ~7,000 | Global, 70+ countries | Considered unstoppable |
| Tor | ~6,500 relays | Global, 80+ countries | Actively resists state censorship |
| Monero | ~3,000 | Global, 50+ countries | High resistance |
| IPFS | ~2,000+ | Global | Moderate resistance |

**Pattern:** Networks with 1,000+ geographically distributed nodes have never been successfully shut down by any government.

#### 8.4.2 LiquidVote Threat Analysis

```
THREAT: Canadian federal government issues seizure orders for LiquidVote nodes

SCENARIO A: 10 nodes in 3 provinces
  • Police obtain 10 warrants from 3 provincial courts
  • Coordinated raid seizes all hardware in one morning
  • Network: DEAD
  • Assessment: TRIVIALLY VULNERABLE

SCENARIO B: 50 nodes in 8 provinces
  • Requires 50 warrants across 8 jurisdictions
  • Cross-provincial coordination is legally complex
  • Some nodes behind residential privacy protections
  • Network: DISRUPTED but some nodes survive; recoverable within days
  • Assessment: VULNERABLE but costly to attack

SCENARIO C: 200 nodes in 10 provinces + 5 nodes outside Canada
  • Requires 200+ warrants across 10+ jurisdictions
  • International nodes cannot be reached by Canadian courts
  • Public backlash from raiding 200 homes makes it politically toxic
  • Network: PARTIALLY DISRUPTED; international nodes keep chain alive
  • Assessment: RESISTANT — politically impractical

SCENARIO D: 1,000 nodes in all 13 provinces/territories + 50 international
  • Logistically impossible to coordinate 1,000 simultaneous seizures
  • Many nodes are Raspberry Pis hidden in closets, basements, garages
  • International nodes provide permanent fallback
  • Even if 80% seized, 200 nodes survive and network continues
  • Network: EFFECTIVELY UNSTOPPABLE
  • Assessment: CENSORSHIP RESISTANT

SCENARIO E: 5,000+ nodes (long-term maturity)
  • Comparable to mid-tier global cryptocurrency networks
  • No government has ever shut down a network of this size
  • Network: UNSTOPPABLE
  • Assessment: SOVEREIGN-GRADE CENSORSHIP RESISTANCE
```

#### 8.4.3 Recommended Node Targets by Phase

| Phase | Infrastructure Nodes | Mining Devices | Provinces | International | Assessment |
|-------|---------------------|---------------|-----------|---------------|------------|
| Phase 2 (Alpha) | 3–5 | 0 | 1–2 | 0 | Lab environment; no censorship resistance |
| Phase 3 (Beta) | 10–20 | 10–50 | 3–5 | 0 | Pilot; vulnerable to focused attack |
| Phase 4 (Scale) | 50–200 | 100–500 | 8–10 | 5–10 | **Minimum viable censorship resistance** |
| Phase 5 (Production) | 200–1,000 | 500–2,000 | 13 | 20–50 | **Strong censorship resistance** |
| Maturity | 1,000–5,000 | 2,000–10,000 | 13 | 100+ | **Sovereign-grade** |

#### 8.4.4 Geographic Distribution Requirements

```
MINIMUM VIABLE DISTRIBUTION (Phase 4):
  ┌──────────────────────────────────────────────────────┐
  │  Western: BC (10), AB (15), SK (5), MB (5)    = 35   │
  │  Central: ON (30), QC (20)                     = 50   │
  │  Atlantic: NB (5), NS (5), PE (2), NL (3)     = 15   │
  │  Northern: YT (2), NT (2), NU (1)             =  5   │
  │  International: US (5), EU (3), other (2)      = 10   │
  │                                                       │
  │  TOTAL: ~115 nodes across 13+ jurisdictions           │
  │  No single province holds > 30% of nodes              │
  │  International nodes ensure continuity under           │
  │  any domestic legal action                             │
  └──────────────────────────────────────────────────────┘
```

### 8.5 Can a Node Mine AND Validate Multiple Chains?

**Yes — this is the core architectural advantage of Verus PBaaS.**

```
A SINGLE HOME NODE CAN SIMULTANEOUSLY:

  1. MINE (PoW):
     • Merge-mine up to 22 PBaaS chains without splitting hash power
     • VerusHash 2.2 is CPU-optimized — no GPU/ASIC required
     • A modern 8-core CPU can effectively mine 22 chains at once
     • Hash rate is identical whether mining 1 chain or 22

  2. STAKE (PoS):
     • Stake VRSC on every chain the node is connected to
     • LiquidVote chain + any active voting chains + main Verus chain
     • Staking requires no additional CPU — it uses wallet UTXOs
     • No minimum balance for PoS (any amount can stake)
     • Staking probability scales with UTXO size

  3. RUN SERVICES:
     • PostgreSQL (distributed database for LiquidFeedback)
     • LiquidVote API server
     • Web server (nginx/caddy)
     • The Graph indexer

HARDWARE REQUIREMENTS (infrastructure node):
  ┌────────────────────────────────────────────────┐
  │  CPU:     4+ cores (8+ recommended for mining) │
  │  RAM:     8 GB minimum, 16 GB recommended      │
  │  Storage: 200+ GB SSD                          │
  │  Network: Broadband (25+ Mbps)                 │
  │  UPS:     Recommended (protects against         │
  │           power flickers corrupting DB)         │
  │                                                │
  │  Suitable hardware:                            │
  │  • Old desktop PC (most common)                │
  │  • Intel NUC or equivalent mini-PC             │
  │  • Raspberry Pi 5 (8GB) — staking + services   │
  │  • Orange Pi 5 — mining + staking + services   │
  │                                                │
  │  Monthly cost: ~$10–20 electricity + internet  │
  └────────────────────────────────────────────────┘
```

### 8.6 Staking Treasury Allocation ("Can Stakers Be Taxed?")

The word "tax" is misleading. What LiquidVote implements is a **transparent treasury allocation defined at chain launch** — the same mechanism used by Zcash (20% development fund), Dash (10% treasury), and Decred (10% treasury). Stakers are not "taxed" after the fact; the chain's economics are publicly defined before anyone participates.

#### 8.6.1 Mechanism

When a PBaaS chain is launched, its economic parameters are baked into the chain definition. These are immutable and publicly auditable:

```
CHAIN LAUNCH DEFINITION (treasury allocation):

  verus -chain=LiquidVote definecurrency '{
    "name":       "FedRef-2027-R042",
    "parent":     "LiquidVote",
    "options":    264,
    "blocktime":  60,
    "endblock":   20160,
    "currencies": ["VRSC"],
    "reward":     10,                  // 10 units per block (native currency)
    "rewardaddress": {
      "voter-stakers":    0.80,        // 80% to stakers (the voters)
      "liquidvote-ops":   0.15,        // 15% to LiquidVote operating fund
      "content-creators": 0.05         // 5% to courseware author fund
    }
  }'

  TRANSPARENCY:
  • Every participant can read the chain's reward allocation before staking
  • The split is enforced by consensus — no one can change it after launch
  • Voters choose to participate knowing the terms
  • This is opt-in by participation, not a retroactive tax
```

#### 8.6.2 Revenue Model from Treasury Allocations

```
NATIONAL REFERENDUM (339 chains × 14 days):

  Per chain:
    Block time:    60 seconds
    Blocks/day:    1,440
    Voting period: 14 days
    Total blocks:  1,440 × 14 = 20,160 blocks per chain
    Reward/block:  10 native units (configurable)
    Total rewards: 20,160 × 10 = 201,600 native units per chain

  Treasury share (15% of block rewards):
    Per chain:    201,600 × 0.15 = 30,240 native units
    All 339:      30,240 × 339 = 10,251,360 native units

  Voter-staker share (80%):
    Per chain:    201,600 × 0.80 = 161,280 native units
    All 339:      161,280 × 339 = 54,673,920 native units

  INTERPRETATION: Voters collectively earn more than 5× what the
  treasury receives. The treasury allocation is a service fee for
  providing the governance infrastructure — not a confiscation.
```

#### 8.6.3 Perception and Acceptability

| Approach | Disclosure | Likely Perception | Precedent |
|----------|-----------|-------------------|-----------|
| Hidden fee skimmed after the fact | None | **Unacceptable** — perceived as theft | (No legitimate precedent) |
| Announced "tax" on existing stakers | After staking begins | **Hostile** — perceived as bait-and-switch | (Would breach trust) |
| **Treasury split defined at chain launch** | **Before anyone joins** | **Acceptable** — standard in crypto | Zcash, Dash, Decred, Cosmos |
| Voluntary donation on top of rewards | Opt-in UI prompt | **Appreciated** but unreliable revenue | Wikipedia annual drive |

**Recommendation:** Use the transparent treasury allocation model. 80/15/5 (staker/treasury/content) is defensible because:
- Voters still earn a meaningful reward for securing the chain
- The 15% funds the infrastructure that makes the vote possible
- The 5% compensates courseware authors who educated the voters
- All three percentages are published on-chain before the first block

### 8.7 Comprehensive Funding Model at Scale

Mobile mining alone cannot fund a national-scale governance platform. The sustainable model requires **five complementary revenue streams**, none of which need to carry the full burden alone.

#### 8.7.1 Revenue Streams

```
┌─────────────────────────────────────────────────────────────────────┐
│                    LiquidVote Revenue Model                         │
│                                                                     │
│  STREAM 1: VOTING CHAIN TREASURY ALLOCATIONS                       │
│  ─────────────────────────────────────────────                      │
│  Source:   15% of block rewards on all LiquidVote-launched chains   │
│  Revenue:  ~10.25M native units per national referendum             │
│  Revenue:  Smaller amounts from municipal/provincial votes          │
│  Cadence:  Per voting event                                         │
│  Scale:    Grows with platform usage                                │
│                                                                     │
│  STREAM 2: LiquidVote CHAIN STAKING REVENUE                           │
│  ──────────────────────────────────────────                         │
│  Source:   LiquidVote chain runs 24/7 with its own block rewards       │
│  Revenue:  Infrastructure nodes stake → treasury gets 15% share     │
│  Cadence:  Continuous (365 days/year)                               │
│  Scale:    Grows with VRSC price and staked balance                 │
│                                                                     │
│  STREAM 3: DEDICATED MINING POOL                                    │
│  ────────────────────────────────                                   │
│  Source:   LiquidVote-operated mining pool (VerusHash 2.2)          │
│  Revenue:  Standard 2% pool fee + voluntary 18% donation            │
│            (total: up to 20% for committed participants)            │
│  Cadence:  Continuous                                               │
│  Scale:    Grows with mining device count (CellHashers, SBCs)       │
│  Devices:  Old phones, Orange Pi 5, dedicated low-power PCs         │
│  Note:     Mining and voting are SEPARATE activities — devices       │
│            mine 24/7, users vote on their everyday phone             │
│                                                                     │
│  STREAM 4: PRIVATE GOVERNANCE-AS-A-SERVICE (GaaS)                  │
│  ──────────────────────────────────────────────                      │
│  Source:   Political parties, unions, co-ops, corporations, NGOs    │
│            pay for managed LiquidVote on THEIR OWN PBaaS chains     │
│  Pricing:  Tiered by organization size                              │
│    Community  (< 1K members):  $5K–15K/yr + $2K–5K per event       │
│    Professional (1K–10K):      $25K–75K/yr + $5K–15K per event      │
│    Enterprise   (10K–100K):    $75K–250K/yr + $15K–50K per event    │
│    National     (100K+):       $250K–1M/yr + negotiated per event   │
│  Architecture: Private chains are COMPLETELY SEPARATE from public   │
│            governance chains — no shared capacity, guaranteed        │
│            resource isolation (see §8.10)                            │
│  Revenue:  Cross-subsidizes free public democracy                   │
│  Cadence:  Annual subscription + per-event fees                     │
│  Scale:    Grows with platform adoption across sectors              │
│  Status:   Blain Cellars has offered to pitch to UCP and PPC        │
│                                                                     │
│  STREAM 5: GRANTS & COMMUNITY FUNDING                               │
│  ──────────────────────────────────────                              │
│  Source:   Civic tech grants, Verus community fund, donations        │
│  Targets:  Knight Foundation, Mozilla, CIRA, Verus community fund   │
│  Revenue:  $50K–300K/year (variable, not dependable as sole source) │
│  Cadence:  Per application cycle                                    │
│  Scale:    Diminishes as self-sustaining streams mature              │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

#### 8.7.2 Cost Model: National Referendum

| Item | Gross Cost | Offset | Net Cost |
|------|-----------|--------|----------|
| Chain launches (339 × 10,000 VRSC) | 3,390,000 VRSC | — | 3,390,000 VRSC |
| 15% treasury from block rewards | — | (10,251,360 native units) | Partial offset (see below) |
| Ballot tx fees (30M × 0.0001) | 3,000 VRSC | — | 3,000 VRSC |
| Cloud surge nodes (30 × $50 × 1 month) | ~$1,500 CAD | — | ~$1,500 CAD |
| **Total gross** | **~3,393,000 VRSC** | | |

**Key nuance on the treasury offset:** The 10.25M native units from treasury allocations are denominated in each riding chain's *native currency*, not in VRSC. These units have value because voters earn them as staking rewards — they represent real economic activity on the chain. However, their convertibility to VRSC depends on whether the riding chain's native currency is bridge-convertible. If voting chains are configured with VRSC as their currency (rather than a custom native token), the treasury share is directly in VRSC and the chain launch cost is substantially offset. This is a chain launch configuration decision — see §8.7.2a below.

#### 8.7.2a DELIBERATION: Native Currency vs VRSC for Ephemeral Voting Chains

> **Status:** OPEN — awaiting Verus community confirmation on PBaaS capabilities (questions posted to Verus Discord, March 2026). This section documents the deliberation transparently so the eventual decision and its rationale are part of the public record.

**Context.** Every PBaaS chain launched via `definecurrency` can mint its own native token or (possibly) be configured to use the parent chain's currency (VRSC). The choice affects the economic model (§8.7.2–§8.7.4), the wind-down procedure (§4.4.4), and the attack surface of every election.

**Design principle (§7.0):** Prefer native atomic blockchain operations over wrapping. Verus Smart Transactions execute DeFi, identity, and currency operations at L1 consensus — no smart contracts, no Turing-complete VM, no re-entrancy risk. Over $500M in on-chain DeFi with zero exploits (source: Toutonghi, M. "Verus Smart Transactions vs Smart Contracts," Medium/VerusCoin, Jul 2023). Any mechanism that layers additional logic on top of these primitives (bridges, AMMs, token conversion) increases attack surface.

##### Option A: Each voting chain mints its own native token

```
MECHANISM:
  - Default PBaaS behavior: definecurrency creates a new token
  - Block rewards, staking rewards, tx fees all in chain-native token
  - Token has no external value — worthless outside the voting chain
  - Bridge converter (gatewayconvertername) adds cross-chain AMM

PROS:
  + Economic isolation: chain's monetary policy is self-contained
  + Security: worthless token means only incentive to attack is
    vote manipulation — no financial theft motive
  + Protocol-default: simplest PBaaS launch configuration
  + If bridge omitted: even smaller attack surface (no AMM)

CONS:
  - Treasury return (§8.7.2) is in a worthless token — no VRSC offset
  - Staker rewards in worthless token — weaker incentive
  - If bridge included: AMM is an additional attack vector
  - Conversion fees (0.025–0.05%) if any value needs recovery

SECURITY ASSESSMENT:
  On an ephemeral chain with a worthless token, the ONLY incentive
  to mount a 51% attack is vote manipulation. There is no financial
  reward for gaining hashrate/stakeweight control. This is a
  meaningful security property for civic elections where "if
  elections can be hacked or gamed, trust in the entire ecosystem
  is destroyed."
```

##### Option B: All voting chains use VRSC as native currency

```
MECHANISM:
  - Chain uses VRSC for block rewards, staking, and tx fees
  - Requires PBaaS to support parent-currency-as-native (TBD — see
    OPTION_SINGLECURRENCY flag 64 in definecurrency, docs sparse)
  - No bridge converter needed for value recovery

PROS:
  + Treasury return directly in VRSC: 30,240 VRSC per chain vs
    10,000 VRSC launch cost = 3× ROI (see §8.7.2 cost table)
  + Staker rewards in VRSC — strong participation incentive
  + No conversion step on wind-down — balances already in VRSC
  + Simpler UX: voters/stakers deal with one currency ecosystem
  + MORE CHAINS = MORE REVENUE, not just more cost

CONS:
  - Financial attack incentive: VRSC on the chain is real money,
    creating a dual incentive to attack (vote manipulation AND theft)
  - VRSC price volatility affects all chains simultaneously
  - Unknown: whether PBaaS supports this configuration at all
  - Unknown: if VRSC-native, where does the block reward VRSC
    come from? (Minted? Escrowed from launch cost? Converted?)

SECURITY ASSESSMENT:
  Real VRSC on chain creates two attack incentives instead of one.
  Acceptable if Verus PoP consensus (50% PoW + 50% PoS + notary
  witnesses) makes 51% attacks economically infeasible regardless.
  Needs quantitative analysis: cost-to-attack vs value-at-stake.
```

##### Option C: Hybrid — persistent chains own currency, ephemeral chains use VRSC

```
MECHANISM:
  - LiquidVote (permanent parent chain): own currency with bridge to VRSC
  - Voting chains (ephemeral): VRSC as native currency
  - GaaS-Private chains: configurable per client

PROS:
  + LiquidVote gets monetary sovereignty for long-term governance
  + Ephemeral chains get VRSC simplicity and 3× ROI
  + Each tier optimized for its lifecycle

CONS:
  - Two models to implement, test, and maintain
  - Complexity in documentation and operator training
  - Still requires PBaaS VRSC-as-native confirmation for ephemeral tier
```

##### Outstanding Questions (posted to Verus Discord, March 2026)

```
Q1: Can a PBaaS chain use VRSC as its native/block-reward currency?
    (via OPTION_SINGLECURRENCY flag 64 or other configuration)
    → Determines feasibility of Options B and C.

Q2: Is there a protocol-level mechanism to sweep remaining balances
    from a PBaaS chain back to the parent before abandonment?
    → Affects wind-down procedure §4.4.4 (currently no SWEEP step).

Q3: Can a PBaaS chain launch WITHOUT a bridge converter?
    → If Option A (worthless token), omitting the bridge reduces
      attack surface. Need to confirm bridge is optional.
```

**Sources consulted:**
- Verus PBaaS documentation: https://docs.verus.io/blockchains/
- Verus currency launch: https://docs.verus.io/currencies/launch-currency.html
- Verus economy (fees): https://docs.verus.io/economy/
- Toutonghi, M. "Verus Smart Transactions vs Smart Contracts," Medium/VerusCoin, Jul 2023
- Toutonghi, M. "Verus Internet Protocol (VIP)," Medium/VerusCoin, Aug 2023

**Decision will be recorded here once Verus community responses are received.**

---

#### 8.7.3 Cost Model: Annual Operations (No Referendum)

| Item | Annual Cost |
|------|------------|
| 200 infrastructure nodes (operator stipends) | $0 (volunteer) — $120K (if $50/month × 200) |
| Development team (3–5 engineers) | $200K–500K CAD |
| Legal, accounting, compliance | $50K CAD |
| Hosting, domains, CI/CD | $20K CAD |
| Community management | $50K CAD |
| **Total annual operating** | **$320K–740K CAD** |

#### 8.7.4 Revenue vs Cost (Steady State, Year 3+)

| Revenue Stream | Conservative | Optimistic |
|----------------|-------------|-----------|
| LiquidVote chain treasury (continuous) | $30K/year | $100K/year |
| Mining pool (500 devices × $2/day × 20%) | $73K/year | $146K/year |
| GaaS — private orgs (3 Community + 2 Professional) | $115K/year | $525K/year |
| GaaS — enterprise tier (0–2 clients) | $0/year | $500K/year |
| Grants & donations | $50K/year | $200K/year |
| Voting chain treasuries (4 events/year) | $50K/year | $200K/year |
| **Total annual revenue** | **$318K/year** | **$1,671K/year** |

**Assessment:** The conservative estimate approaches minimum operations ($318K vs $320K minimum) and becomes self-sustaining with even one additional GaaS client. The optimistic estimate provides strong margin for growth. The GaaS model replaces flat "institutional licensing" with tiered pricing that scales with organization size, and is a materially larger opportunity because it serves not just political parties but unions, cooperatives, professional associations, corporate boards, and NGOs — each on their own dedicated PBaaS chains with guaranteed resource isolation from public governance (see §8.10).

#### 8.7.5 The Bootstrap Problem

The revenue model requires a functioning platform to generate revenue, but building the platform requires funding. This is the classic startup bootstrap problem. The phased approach:

```
BOOTSTRAP SEQUENCE:
  ┌──────────────────────────────────────────────────────────────────┐
  │                                                                  │
  │  Year 0 (current):                                               │
  │    Revenue: $0                                                   │
  │    Funding: Volunteer labor + personal investment                │
  │    Deliverables: White paper, architecture, prototype            │
  │                                                                  │
  │  Year 1 (Phase 1–2):                                             │
  │    Revenue: First grant applications                             │
  │    Funding: Grants ($50K–100K) + volunteer labor                 │
  │    Deliverables: Working prototype, 3–5 nodes, 1 party pilot     │
  │                                                                  │
  │  Year 2 (Phase 3–4):                                             │
  │    Revenue: First GaaS client + mining pool starts                │
  │    Funding: GaaS ($100K) + grants ($100K) + mining ($50K)         │
  │    Deliverables: 50+ nodes, multi-chain capability, 2+ clients   │
  │                                                                  │
  │  Year 3+ (Phase 5):                                              │
  │    Revenue: Multiple streams active                              │
  │    Funding: Self-sustaining ($350K+/year)                        │
  │    Deliverables: Public launch, 200+ nodes, national capability  │
  │                                                                  │
  └──────────────────────────────────────────────────────────────────┘
```

#### 8.7.6 Sustainability Analysis: Does This Model Require Perpetual Donations?

> **Whitepaper reference:** [WHITEPAPER.md §20.2 — Funding Model](WHITEPAPER.md#20-known-weaknesses--open-gaps--an-honest-assessment)

Stream 5 (Grants & Community Funding) is, by definition, donation-dependent. The critical business question is whether Streams 1–4 can sustain operations without it.

```
SELF-SUSTAINABILITY BREAKEVEN (no grants):

  Protocol-generated revenue (Streams 1–3):
    Stream 1: Voting chain treasury        $50K (conservative)
    Stream 2: LiquidVote staking              $30K (conservative)
    Stream 3: Mining pool                  $73K (conservative, includes
                                                 voluntary 18% contribution)
    ─────────────────────────────────────────────
    Subtotal (protocol):                  $153K/year

  Earned revenue needed (Stream 4 GaaS):
    Minimum operating cost:               $320K/year
    GaaS must deliver:                    $320K - $153K = $167K/year

  GaaS BREAKEVEN SCENARIOS:
  ┌──────────────────────────────────────────────────────────────┐
  │  Scenario A: 4 Community + 3 Professional                    │
  │    4 × $10K + 3 × $50K = $190K ✓ (self-sustaining)          │
  │                                                              │
  │  Scenario B: 2 Professional + 1 Enterprise                   │
  │    2 × $50K + 1 × $75K = $175K ✓ (self-sustaining)          │
  │                                                              │
  │  Scenario C: Current conservative (3 Comm + 2 Prof) = $115K  │
  │    $153K + $115K = $268K vs $320K → $52K shortfall ✗         │
  │    ONE additional Professional client closes the gap ✓       │
  └──────────────────────────────────────────────────────────────┘

  WORST-CASE (strip voluntary mining donation to 2% fee only):
    Stream 3 drops from $73K to ~$7K
    Protocol revenue: $87K
    GaaS must deliver: $233K/year
    Required: ~3 Professional + 1 Enterprise tier, or equivalent
    Still achievable — but GaaS becomes even more critical
```

**Assessment:**

| Question | Answer |
|----------|--------|
| Does the model require perpetual donations? | **No** — grants are an explicit bridge (Years 0–2), not a permanent crutch |
| Is it self-sustaining at conservative projections? | **Almost** — $52K short ($268K vs $320K), closed by one additional GaaS client |
| What is the single most critical stream? | **GaaS (Stream 4)** — it must deliver $167K–$233K/year for full independence from grants |
| What is the weakest assumption? | Stream 3 mining pool: the $73K figure assumes 500 miners contributing 20% including a voluntary 18%; reliable portion (2% fee) is only ~$7K |
| When does the model become self-sustaining? | **Year 3** if GaaS adoption reaches Scenario A or B above. Year 2 if early GaaS client acquisition exceeds expectations. |
| What if GaaS fails? | Streams 1–3 alone produce $87K–$153K — insufficient for minimum operations. The model would depend on grants indefinitely. **GaaS is not optional.** |

**Design intent:** Stream 5 (Grants) is a **runway**, not a life-support machine. The model is architected so that every protocol-generated stream (1–3) grows automatically with platform usage, while the earned-revenue stream (4, GaaS) grows with organizational adoption. The grant runway buys time for Streams 1–4 to mature. If GaaS achieves even modest traction (5–7 paid organizations), the model is self-sustaining without any donations.

#### 8.7.7 Critical Gap: Full-Scale Governance Chain Count and True Cost

**Problem:** The revenue and cost projections in §8.7.2–8.7.4 are scoped to **one national referendum** (339 chains, 14 days, ~4 events/year). But LiquidVote's stated mission is **continuous governance across all three levels** — federal, provincial, and municipal — including the Shadow Parliament (§6), everyday deliberation, candidate elections, and referendums. The chain requirements for full-scale operations are vastly larger than a single federal event.

```
CANADA'S GOVERNANCE REALITY:

  FEDERAL LEVEL:
    338 federal ridings
    Per referendum: 339 chains (338 riding + 1 tally) × 14 days ephemeral
    Parliament sits ~135 days/year introducing ~200–300 bills/session
    Shadow Parliament: deliberation on ~200 bills/year
    Chain requirement: 339 per referendum/election +
                       ongoing deliberation chains (see below)

  PROVINCIAL/TERRITORIAL LEVEL:
    13 provinces/territories
    Riding counts: ON=124, QC=125, BC=87, AB=87, MB=57, SK=61,
                   NS=55, NB=49, NL=40, PE=27, NT/NU/YT=1 each
    Total provincial ridings: ~717
    Each province holds elections, by-elections, referendums
    Each legislature introduces 50–200 bills/session
    Shadow Parliament: deliberation on ~1,000+ bills/year (all provinces)
    Chain requirement: up to 717 riding chains + 13 tally chains
                       per simultaneous provincial event

  MUNICIPAL LEVEL:
    ~3,500 municipalities in Canada (Statistics Canada)
    ~50 major cities (pop > 50K) with active councils
    City councils vote on 100–500 motions/year each
    Even limiting to 50 major cities: 50 × ~200 motions = ~10,000 votes/year
    Chain requirement: at minimum 1 chain per municipal vote
    At full scale (3,500 municipalities × periodic votes):
      potentially thousands of chains per year

FULL-SCALE CHAIN COUNTS (ANNUAL):
  ┌─────────────────────────────────────────────────────────────────────┐
  │                                                                     │
  │  SCENARIO A: MINIMAL (Y1–Y2 realistic)                             │
  │    1 federal referendum:           339 ephemeral chains             │
  │    Shadow Parliament (federal):    1 persistent chain               │
  │    2 pilot municipalities:         2 × 5 votes = 10 ephemeral      │
  │    ──────────────────────────────────────────────                   │
  │    Total: ~350 chains/year                                          │
  │    Launch cost: 350 × 10,000 = 3,500,000 VRSC                      │
  │                                                                     │
  │  SCENARIO B: GROWTH (Y3–Y5 target)                                 │
  │    2 federal events (referendum + election):  678 chains            │
  │    Shadow Parliament (fed + 4 provinces):     5 persistent chains   │
  │    4 provincial events:                       ~300 chains           │
  │    20 municipal pilots (10 votes each):       200 chains            │
  │    ──────────────────────────────────────────────                   │
  │    Total: ~1,183 chains/year                                        │
  │    Launch cost: 1,183 × 10,000 = 11,830,000 VRSC                   │
  │                                                                     │
  │  SCENARIO C: MATURITY (Y5+ full deployment)                        │
  │    2 federal events:                          678 chains            │
  │    Shadow Parliament (all 3 levels):          64 persistent chains  │
  │      (1 federal + 13 provincial + 50 municipal)                    │
  │    6 provincial events (across provinces):    ~600 chains           │
  │    50 cities × 20 votes/year:                 1,000 chains          │
  │    Community/riding association votes:         200 chains            │
  │    ──────────────────────────────────────────────                   │
  │    Total: ~2,542 chains/year (+64 persistent)                       │
  │    Launch cost: 2,542 × 10,000 = 25,420,000 VRSC                   │
  │    Persistent chain costs: 64 × 10,000 = 640,000 VRSC (one-time)  │
  │                                                                     │
  │  SCENARIO D: ASPIRATIONAL (all municipalities)                      │
  │    All of Scenario C, plus:                                         │
  │    3,500 municipalities × 5 votes/year:       17,500 chains         │
  │    ──────────────────────────────────────────────                   │
  │    Total: ~20,042 chains/year                                       │
  │    Launch cost: 200,420,000 VRSC (impractical at current scale)     │
  │                                                                     │
  └─────────────────────────────────────────────────────────────────────┘
```

##### Impact on Revenue Projections

The existing revenue model (§8.7.4) assumes "4 events/year" for Stream 1 (voting chain treasury), estimating $50K–$200K. This needs re-examination:

```
TREASURY REVENUE AT SCALE (Stream 1):

  Per chain: 20,160 blocks × 10 units × 15% = 30,240 native units
  Value per chain (at $0.01/unit): $302

  Scenario A (350 chains):    350 × $302 = $106K/year treasury
  Scenario B (1,183 chains):  1,183 × $302 = $357K/year treasury ✓
  Scenario C (2,542 chains):  2,542 × $302 = $768K/year treasury ✓
  Scenario D (20,042 chains): 20,042 × $302 = $6.1M/year treasury ✓

  OBSERVATION: Treasury revenue SCALES WITH CHAIN COUNT.
  More governance activity → more chains → more treasury income.
  The revenue model is NOT static — it improves at scale.
```

But the **cost side** also scales:

```
CHAIN LAUNCH COST AT SCALE:

  Scenario A: 3,500,000 VRSC → at $0.50/VRSC = $1.75M
  Scenario B: 11,830,000 VRSC → at $0.50/VRSC = $5.9M
  Scenario C: 25,420,000 VRSC → at $0.50/VRSC = $12.7M
  Scenario D: 200,420,000 VRSC → at $0.50/VRSC = $100.2M (impractical)

  CRITICAL QUESTION: Does the treasury return offset the launch cost?

  Per chain: launch cost = 10,000 VRSC
             treasury return = 30,240 native units (in chain currency)
             IF chain currency = VRSC: net return per chain = 20,240 VRSC
             → CHAIN LAUNCHES ARE PROFITABLE (3× return) if the chain
                uses VRSC as its currency
             IF chain currency ≠ VRSC: return is in a different token
             → Value depends on convertibility and market price
             → This is the chain launch configuration decision (§8.7.2a)

  REVISED ASSESSMENT: If voting chains use VRSC as their currency,
  every chain launch is a net positive investment (10,000 VRSC in,
  ~30,000+ VRSC out including staker+treasury shares). The operating
  fund's 15% (30,240 VRSC) alone provides 3× return on the launch
  cost. MORE CHAINS = MORE REVENUE, not just more cost.
```

##### Infrastructure Scaling Implications

```
MINERS NEEDED (merge-mining at 22 chains/miner):

  Scenario A (350 concurrent):    350 ÷ 22 = 16 miners × 5× = 80
  Scenario B (1,183 concurrent):  Worst case all at once: 54 miners × 5× = 270
    (In practice, events are staggered — peak concurrent ~500: 114 miners)
  Scenario C (2,542 chains/yr):   Peak concurrent ~800: 182 miners × 3× = 546
  Scenario D:                     Peak concurrent ~3,000+: 682+ miners needed

  AT 200 INFRASTRUCTURE NODES (Production phase):
    200 nodes × 22 chains/miner = 4,400 chain slots
    Sufficient for Scenarios A–B comfortably
    Scenario C is reachable with 500+ nodes (Maturity phase)

  NODE SCALING REQUIREMENT:
    Phase     | Nodes  | Concurrent Chain Capacity | Sufficient For
    ──────────|────────|──────────────────────────|──────────────
    Scale     | 200    | 4,400                    | Scenario A–B
    Production| 1,000  | 22,000                   | Scenario C+
    Maturity  | 5,000  | 110,000                  | Scenario D+
```

##### Honest Assessment: Is Full-Scale Funding Achievable?

```
LIKELIHOOD ASSESSMENT:

  SCENARIO A (Minimal — pilot + 1 federal event):
    Chain cost: ~$1.75M VRSC (3.5M VRSC at $0.50)
    Treasury return: ~$106K cash + VRSC recovery (if VRSC-denominated)
    GaaS needed: $167K (unchanged from §8.7.6)
    VERDICT: ACHIEVABLE — this is the current model, already analyzed ✓
    LIKELIHOOD: MODERATE (60–70%) — depends on GaaS traction + first event

  SCENARIO B (Growth — multi-level governance):
    Chain cost: ~$5.9M (11.83M VRSC at $0.50)
    Treasury return: ~$357K/year
    Operating cost: $500K+ (more nodes, more orchestration complexity)
    Revenue needed from GaaS: $143K+ (treasury alone nearly covers ops)
    VERDICT: ACHIEVABLE IF chains use VRSC as currency (self-funding)
    LIKELIHOOD: MODERATE (50–60%) — depends on provincial adoption +
                municipal pilots + VRSC price stability

  SCENARIO C (Maturity — 50 cities active):
    Chain cost: ~$12.7M (but each chain returns 3×, so net positive)
    Treasury return: ~$768K/year
    Operating cost: $740K–$1.5M (500+ nodes, full dev team, multi-level)
    Revenue needed from GaaS: supplemental ($0–$700K depending on ops cost)
    VERDICT: SELF-SUSTAINING IF VRSC-denominated chains work as modeled
    LIKELIHOOD: LOW-MODERATE (30–40%) — requires massive community growth,
                proven multi-chain orchestration, actual municipal adoption

  SCENARIO D (All 3,500 municipalities):
    Chain cost: ~$100M VRSC — requires enormous operating fund
    VERDICT: NOT ACHIEVABLE at current scale. Would require either:
      (a) massive VRSC price appreciation, or
      (b) government co-funding (becoming partly what the project avoids), or
      (c) municipal self-service (each city funds its own chain launches)
    LIKELIHOOD: VERY LOW (<10%) without structural changes
    NOTE: Municipal self-service model (cities launch their own chains,
          similar to GaaS but for governments) could resolve this — but
          this is essentially a government contract, not self-funding.
```

##### Key Finding: The Deliberation Gap

The most significant unmodeled cost is **ongoing deliberation.** The Shadow Parliament is described as a continuous feature where citizens deliberate and vote on real bills year-round. This implies:

- **Persistent deliberation chains** running 24/7 (not ephemeral 14-day chains)
- Each jurisdiction level needs at least one persistent chain for ongoing deliberation
- 1 federal + 13 provincial + 50 municipal = **64 persistent chains minimum**
- Persistent chains have permanent operating costs: nodes, staking, storage

However, there is a critical architectural distinction: **deliberation does not require its own ephemeral chain.** Deliberation data is stored on persistent PBaaS chains (shared or dedicated) via the distributed PostgreSQL layer backed by Verus fractal chains (see §7). All data is on-chain for long-term recoverability and distributed archival. Only the **final formal voting phase** (Tier 3) requires a dedicated ephemeral PBaaS chain with ZK secret ballot. The Shadow Parliament's deliberation (discussion, suggestions, opinions) occurs on persistent chains, with only significant issues escalating to ephemeral voting chains. See §8.11.1 for the three-tier architecture and chain-sharing heuristics.

This means the "64 persistent chains" estimate is **overstated for launch** — small-volume jurisdictions can share persistent chains (see §8.11.1 heuristics), with dedicated chains provisioned as volume thresholds are crossed. The chain-per-vote requirement applies only to Tier 3 events (typically 1–14 days per issue).

**Revised per-issue voting cost:** Each Shadow Parliament bill vote requires one ephemeral chain launch (10,000 VRSC, ~$5,000 at $0.50/VRSC). At 200 federal bills + 1,000 provincial bills + 10,000 municipal motions = 11,200 votes/year:
- Chain launch cost: 11,200 × 10,000 = 112,000,000 VRSC (~$56M)
- **This is clearly unaffordable for per-issue voting.**

**Implication:** Not every Shadow Parliament deliberation can result in an on-chain vote. The system MUST have a **significance threshold** — only issues that reach sufficient citizen support in the deliberation phase (LiquidFeedback's existing quorum mechanism) would trigger an ephemeral voting chain. At a 5% trigger rate: 11,200 × 5% = 560 votes/year → 5,600,000 VRSC ($2.8M) → still substantial but within reach at Scenario C node capacity. At 1% trigger: 112 votes/year → 1,120,000 VRSC ($560K) → manageable.

**This is a design decision that has not been made.** The tradeoff between democratic access (every deliberation gets a vote) and economic feasibility (only significant issues get on-chain votes) must be explicitly designed and documented.

##### Summary: Critical Financial Variables Not Previously Modeled

| Variable | Current Model Assumption | Reality | Impact |
|----------|-------------------------|---------|--------|
| Chain count per year | 339 × 4 = 1,356 | 350–20,000+ depending on governance scope | 1×–15× underestimate |
| Governance levels | Federal referendums only | Federal + 13 provincial + ~3,500 municipal | Massive cost multiplier |
| Deliberation chains | Not modeled | Persistent chains (shared or dedicated) for all tiers; all data on-chain via distributed PostgreSQL backed by Verus fractal chains | One-time cost per persistent chain; see §8.11.1 heuristics |
| Shadow Parliament votes | Not costed | 112–11,200 ephemeral chains/year | $560K–$56M VRSC at $0.50 |
| Municipal self-service | Not modeled | Cities could fund their own chains | Revenue opportunity, not cost |
| Provincial riding counts | Not included | 717 total provincial ridings | Comparable to federal scale per event |
| VRSC-denominated chains | "Configuration decision" | **THE** critical financial lever: if yes, chains are 3× net positive | Changes entirety of cost model |
| Operating cost at scale | $320K–$740K (200 nodes) | $740K–$2M+ (500–5,000 nodes) | 2×–6× cost increase at maturity |

**Bottom line:** The financial model as currently documented is achievable for **Scenario A** (pilot + occasional federal events) and plausible for **Scenario B** (multi-level growth). Full-scale deployment (Scenario C–D) requires the VRSC-denominated chain decision to be resolved favorably, a significance threshold for Shadow Parliament votes, and likely a municipal self-service model where cities and provinces co-fund their own governance chains. The model is not broken — but it is incomplete. It was designed for a referendum platform and needs to be extended to continuous multi-level governance economics. **See §8.11 for the three structural innovations that close this gap.**

### 8.8 Mobile Mining (Revised Role)

The original self-funding vision centered on mobile mining as the primary revenue source. After honest assessment, mobile mining is **one stream among five** — important but not dominant.

**Concept:** LiquidVote operates a Verus mining pool. Participants contribute dedicated devices.

```
LiquidVote Mining Pool
   │
   ▼
Dedicated mining devices (NOT everyday phones):
   │
   ├─ CellHasher rigs (old phones, screens/batteries removed)
   ├─ Orange Pi 5 / Raspberry Pi 5 boards
   ├─ Old desktops/laptops left running
   │
   ▼
Mining rewards distributed:
   │
   ├─ 70% → Device owner's wallet (incentive to keep mining)
   ├─ 20% → LiquidVote operating fund
   └─ 10% → Content creator fund (courseware authors)
```

**Critical resource constraint (unchanged):** Verus's VerusHash 2.2 algorithm saturates all CPU cores during mining. Mining and normal phone use **cannot coexist**. The Verus community uses dedicated devices — not daily-use smartphones. The "mine while you vote" framing is retired; mining is presented as a **separate contribution** requiring a dedicated device.

**Realistic revenue per device:**
- An 8-core ARM SBC mining 24/7 earns roughly $1–3/day in VRSC (varies with hash rate, difficulty, and price)
- 20% pool contribution = $0.20–0.60/day per device
- 1,000 devices × $0.40/day × 365 = ~$146,000/year to operating fund
- 5,000 devices × $0.40/day × 365 = ~$730,000/year to operating fund

> Source: #macro-ideas, Kyle Kemper, Aug 2022; WS29; Verus community CellHasher documentation

### 8.9 Voter Gas Bootstrap: Self-Funding Public Staking

> **Whitepaper reference:** [WHITEPAPER.md §20.1 — The Gas Cost Problem](WHITEPAPER.md#20-known-weaknesses--open-gaps--an-honest-assessment)

The founding principle is that **citizens never pay to vote.** But on a blockchain, every transaction costs gas, and staking requires holding native tokens. How do voters get staking power without buying cryptocurrency and without a government handout (with strings attached)?

**Answer:** The voting chain itself generates the tokens it needs. The system self-funds through a circular loop seeded by the chain launch cost.

#### 8.9.1 The Self-Funding Loop

```
VOTER GAS BOOTSTRAP SEQUENCE:

  1. ELECTION ANNOUNCED
     Operating fund holds VRSC from revenue streams (GaaS, mining, staking, grants)
     No government money required — all revenue is earned or donated voluntarily

  2. CHAIN LAUNCHED (10,000 VRSC per riding chain)
     5,000 VRSC → LiquidVote miners/stakers (chain security bootstrap)
     5,000 VRSC → block reward pool on new chain
     [The Verus protocol creates native tokens as block rewards — this is math, not money]

  3. INFRASTRUCTURE NODES BOOTSTRAP PoS (first few hours)
     Before most voters connect, infrastructure node operators stake on the chain
     They validate initial blocks, earning early rewards
     Chain is live and secure before the first citizen arrives

  4. VOTER CONNECTS (via app — seamless, no crypto visible)
     App detects active voting chain for voter's riding
     App requests gas grant from Voter Gas Faucet (operating fund)
     Faucet sends ~0.01 native units to voter's on-chain address
     This is enough for 100+ transactions at 0.0001 per tx fee
     THE VOTER SEES NONE OF THIS — they see "You're now participating
     in the Edmonton Centre referendum"

  5. AUTO-STAKE AMPLIFIES THE GRANT (immediate, automatic)
     App auto-stakes voter's balance on the voting chain
     Voter earns PoS block rewards on every PoS block (~every 2 min)
     Within hours, earned rewards exceed the initial faucet grant
     The voter's staking balance compounds silently in the background

  6. VOTER CASTS BALLOT
     App uses a tiny portion of earned rewards to pay tx fee (0.0001)
     ZK ballot signed and submitted to riding chain
     Voter sees: "Vote submitted ✓"
     Voter does NOT see: wallets, gas, transaction hashes, or VRSC

  7. TREASURY REPLENISHMENT
     15% of ALL block rewards flow to operating fund throughout the
     14-day voting period → this partially offsets chain launch cost
     AND replenishes the Voter Gas Faucet for future elections
```

#### 8.9.2 Cost Analysis: Why the Faucet Is Trivially Cheap

```
PER RIDING CHAIN (14-day referendum):

  Chain output:
    Blocks:          20,160 (1,440/day × 14 days)
    Reward/block:    10 native units
    Total rewards:   201,600 native units

  Faucet cost:
    Voters per riding:     ~100,000
    Grant per voter:        0.01 native units
    Total faucet cost:      100,000 × 0.01 = 1,000 native units

  Faucet as % of output:   1,000 / 201,600 = 0.50%

  Treasury share (15%):    30,240 native units per chain
  Faucet cost:             1,000 native units per chain
  Treasury covers faucet:  30.24× over    ← massively self-sustaining

FOR NATIONAL REFERENDUM (339 chains):

  Total faucet cost:       339 × 1,000 = 339,000 native units
  Total treasury share:    339 × 30,240 = 10,251,360 native units
  Net treasury after faucet: 9,912,360 native units
  Faucet is 3.3% of treasury — trivial overhead
```

#### 8.9.3 The Seamless UX: Crypto Abstraction Layer

Voters never interact with cryptocurrency. The app presents a clean civic interface:

| What the voter sees | What happens behind the scenes |
|---|---|
| "Tap to join the Edmonton Centre referendum" | App connects to riding chain RPC, requests faucet gas |
| "You're now helping to secure this election" | App auto-stakes voter's balance, PoS validation begins |
| Progress bar: "Your ballot is being recorded..." | App signs ZK ballot tx, pays 0.0001 gas, submits to chain |
| "Vote submitted ✓" | Transaction confirmed in next block |
| "You earned 1.2 participation credits" | PoS rewards accumulated in local wallet (gamification overlay) |

**The voter never needs to:**
- Understand blockchain or cryptocurrency
- Hold, buy, or manage crypto tokens
- Approve transactions or manage wallets
- Pay fees of any kind
- Interact with any financial interface

**The operating fund never needs:**
- Government grants with strings attached
- Taxpayer money
- Token sales or ICO proceeds (Verus had no ICO — LiquidVote won't either)
- Investor equity that compromises independence

> Source: #💬︱general-chat, LukaBloomRox, Jun 2023 (self-funding model); #🏦︱treasury, Monkins, Jan 2023 (chain economics); #📝︱working-session-notes, WS33 (token gas fees)

### 8.10 Public/Private Chain Separation & Governance-as-a-Service

> **Whitepaper reference:** [WHITEPAPER.md §17 — Public/Private Chain Separation](WHITEPAPER.md#17-funding--sustainability)

The community deliberated early on that political parties, unions, cooperatives, and corporations should be able to use LiquidVote's infrastructure for their own governance. But a hard architectural constraint applies: **private organizational use must NEVER take capacity away from public governance at any level of government.**

The solution: private organizations launch their own PBaaS chains, completely separate from the public governance chain hierarchy.

#### 8.10.1 Architecture: Strict Chain Isolation

```
VERUS MAINNET
  │
  ├─── LiquidVote (persistent — PUBLIC infrastructure chain)
  │     │
  │     ├── PUBLIC GOVERNANCE CHAINS (transient, free for citizens)
  │     │     ├── FedRef-2027-Riding-001 ... -338
  │     │     ├── FedRef-2027-Tally
  │     │     ├── ProvRef-ON-2027-Riding-001 ... -124
  │     │     ├── MuniRef-Calgary-2027
  │     │     └── [any level of government — all free, all separate]
  │     │
  │     │     CAPACITY: Dedicated infrastructure nodes + voter stakers
  │     │     FUNDING:  Operating fund (GaaS revenue cross-subsidizes this)
  │     │     COST:     $0 for ALL citizens, ALWAYS
  │     │
  │     └── PRIVATE GOVERNANCE CHAINS (persistent + transient, fee-based)
  │           │
  │           ├── UCP.LiquidVote (United Conservative Party)
  │           │     ├── UCP-Leadership-2027
  │           │     ├── UCP-Policy-Q3-2027
  │           │     └── UCP-AGM-2027
  │           │
  │           ├── Unifor.LiquidVote (union)
  │           │     ├── Unifor-Contract-GM-2027
  │           │     └── Unifor-Executive-2027
  │           │
  │           ├── LSUC.LiquidVote (Law Society)
  │           │     └── LSUC-Bencher-Election-2027
  │           │
  │           └── TechCorp.LiquidVote (corporation)
  │                 └── TechCorp-Board-Q2-2027
  │
  │           CAPACITY: Each org runs on its OWN nodes (managed or self-hosted)
  │           FUNDING:  Paid by the organization (GaaS fees)
  │           NO public chain resources consumed — GUARANTEED ISOLATION
  │
  └─── [Other PBaaS chains on Verus — unrelated to LiquidVote]
```

**Guaranteed resource isolation:** Private chains run on separate PBaaS instances with their own miners and stakers. Even during peak private-org voting, not a single byte of bandwidth, not a single block of capacity, and not a single CPU cycle is diverted from public governance chains. This is enforced by the PBaaS architecture itself — each chain is a fully independent blockchain.

#### 8.10.2 GaaS Pricing Tiers

| Tier | Org Size | Annual Platform Fee | Per-Event Fee | Includes |
|------|----------|-------------------|--------------|----------|
| Community | < 1,000 members | $5K–15K | $2K–5K | 1 persistent chain, shared managed nodes, email support |
| Professional | 1,000–10,000 | $25K–75K | $5K–15K | 1 persistent chain, dedicated nodes, priority support, custom branding |
| Enterprise | 10,000–100,000 | $75K–250K | $15K–50K | Multi-chain, SLA, dedicated infrastructure, identity integration |
| National | 100,000+ | $250K–1M | Negotiated | White-glove, multi-chain, unlimited events, dedicated team |

**Government tiers (Stream 6 — see §8.11.3 for economics):**

| Tier | Population | Annual Platform Fee | Per-Event Fee | Includes |
|------|----------|-------------------|--------------|----------|
| Small Town | < 10,000 | $3K–8K | $1K–3K | 1 chain, shared managed nodes |
| Mid-City | 10,000–100,000 | $10K–30K | $3K–8K | 1–3 chains, managed nodes |
| Major City | 100,000–500,000 | $30K–80K | $8K–20K | Multi-chain, dedicated nodes |
| Metro | 500,000+ | $80K–200K | $20K–50K | Full sharding, SLA, dedicated team |

**What's included in every tier:**
- Dedicated PBaaS chain(s) completely separate from public infrastructure
- LiquidVote + LiquidFeedback platform (deliberation, delegation, voting)
- VerusID-based identity for all members (under the org's namespace, e.g. `member.UCP.LiquidVote@`)
- Automatic voter gas faucet for members (same §8.9 mechanism, funded by the org)
- ZK secret ballot capability
- Result reporting and audit trail

**What varies by tier:**
- Node management (shared → dedicated → self-hosted option)
- Support level (email → priority → SLA → dedicated team)
- Number of events per year (4 → 12 → unlimited)
- Custom features (branding, integrations, reporting dashboards)

#### 8.10.3 Who Would Pay?

| Sector | Example Organizations | Use Cases |
|--------|----------------------|----------|
| Political parties | UCP, PPC, NDP, Liberal, Green, BQ | Leadership races, policy votes, riding association governance |
| Unions | Unifor, CUPE, Teamsters, CUPW | Contract ratification votes, executive elections |
| Professional associations | Law societies, medical colleges, CPA | Regulatory votes, board elections, code of conduct changes |
| Cooperatives | Credit unions, agricultural co-ops | Member governance, board elections |
| Corporate governance | Public/private companies | Shareholder votes, board decisions |
| Universities | Student government, faculty senate | SGA elections, tenure committee votes |
| NGOs & foundations | Greenpeace, Red Cross, United Way | Board governance, policy direction |
| Indigenous governance | First Nations, Métis, Inuit orgs | Self-determination, treaty implementation |
| International | Foreign political parties, EU orgs, UN agencies | Same platform, dedicated chains |

#### 8.10.4 The Cross-Subsidy Model

Private GaaS revenue is the primary mechanism that funds free public democracy:

```
CROSS-SUBSIDY FLOW:

  PRIVATE ORGANIZATIONS (pay)        PUBLIC CITIZENS (free)
  ┌────────────────────────┐         ┌────────────────────────┐
  │ UCP pays $75K/year     │         │ 30M Canadians pay $0   │
  │ Unifor pays $50K/year  │─────┐   │ All gas fees absorbed  │
  │ LSUC pays $25K/year    │     │   │ All chain launches     │
  │ 5 more orgs pay $XXK   │     │   │   funded by op. fund   │
  └────────────────────────┘     │   │ Voter Gas Faucet free  │
                                 │   └────────────────────────┘
  Mining Pool ($73K–146K) ───────┤             ▲
  LiquidVote Staking ($30K–100K) ───┤             │
  Voting Treasuries ($50K–200K) ─┤      ┌──────┴───────┐
  Grants ($50K–200K, Y0–2) ──────┤      │  OPERATING   │
                                 └─────▶│    FUND      │
                                        │              │
                                        │ Pays for:    │
                                        │ • Chain launches
                                        │ • Gas faucet
                                        │ • Development
                                        │ • Infrastructure
                                        │ • Content creators
                                        └──────────────┘

  NO government grants with strings attached.
  NO ICO, no token sale, no pre-mine (Verus's ethos).
  NO investor equity that compromises independence.
  Revenue is earned from USEFUL SERVICES to willing buyers.
```

> Source: #💬︱general-chat, LukaBloomRox, Jun 2023 (self-funding); #🏦︱treasury, Monkins, Jan 2023 (chain economics, LP tokens, sub-ID pricing); #📝︱working-session-notes, WS33 (gas fees as utility token); Blain Cellars, Aug 2025 (UCP/PPC pitch offer)

### 8.11 Scalable Governance Economics: Resolving the Full-Scale Gap

> **Whitepaper reference:** [WHITEPAPER.md §20.3 — Full-Scale Governance Cost](WHITEPAPER.md#20-known-weaknesses--open-gaps--an-honest-assessment)

§8.7.7 demonstrated that the financial model — designed for occasional federal referendums — does not scale to continuous multi-level governance. The chain-per-vote assumption (10,000 VRSC each) makes Shadow Parliament operations, provincial elections, and municipal governance unaffordable at the rates described.

This section proposes **three structural innovations** that, applied together, close the gap for all four scenarios. Each is independently valuable; combined, they transform the economics from "Scenario A only" to "all scenarios viable."

#### 8.11.1 Innovation 1: Three-Tier Voting Architecture

**The problem restated:** If every Shadow Parliament deliberation triggers its own ephemeral PBaaS chain, 11,200 government actions/year × 10,000 VRSC = 112M VRSC ($56M at $0.50) — clearly unaffordable.

**Design constraint: ALL data on-chain.** Unlike traditional systems that store deliberations in an off-chain database, LiquidVote's architecture uses Verus fractal blockchains as the storage layer for the distributed PostgreSQL (see §7). This means every deliberation, vote, and result is committed to a chain — ensuring long-term recoverability, distributed archival, and tamper-evidence. The cost optimization is therefore not "off-chain vs on-chain" (everything is on-chain) but **shared chains vs dedicated chains** and **persistent chains vs ephemeral chains**.

**Solution: Three tiers of democratic engagement, differentiated by chain architecture and voting mechanism.**

```
THREE-TIER VOTING ARCHITECTURE (all tiers on-chain):

  ┌─────────────────────────────────────────────────────────────────┐
  │  TIER 1: LIGHTWEIGHT DELIBERATION (shared persistent chain)     │
  │  ──────────────────────────────────────────────────────         │
  │  Where:       Shared persistent PBaaS chain (multi-tenant)      │
  │               Multiple small clients/jurisdictions share one    │
  │               chain; all data committed to chain storage layer  │
  │  Cost:        Transaction fees only (~0.0001 VRSC/tx)           │
  │               Shared chain launch: amortized across tenants     │
  │  Privacy:     Pseudonymous (LiquidFeedback-level, not ZK)      │
  │  Use:         Informal polls, temperature checks, low-stakes    │
  │               deliberations, riding association business        │
  │  Trigger:     Any member can start; no threshold required       │
  │  Result:      Stored on shared chain; in-app display; provable  │
  │  Delegation:  ✓ Full transitive delegation supported            │
  │  Example:     "Do you support banning plastic bags?"            │
  │  Share:       ~75% of all democratic interactions               │
  │                                                                 │
  │  TIER 2: FORMAL DELIBERATION (dedicated persistent chain)       │
  │  ──────────────────────────────────────────────────────         │
  │  Where:       Dedicated persistent PBaaS chain per jurisdiction │
  │               or client that has crossed the chain-sharing      │
  │               heuristic threshold (see below)                   │
  │  Cost:        10,000 VRSC one-time chain launch + tx fees       │
  │               Ongoing: node operating costs (shared infra)      │
  │  Privacy:     LiquidFeedback-level (not ZK secret ballot)       │
  │  Use:         Shadow Parliament positions on bills, advisory    │
  │               opinions, formal policy deliberation              │
  │  Trigger:     Deliberation reaches quorum in LiquidFeedback     │
  │               (existing quorum mechanics: initiative quorum,    │
  │               issue quorum per LF documentation)                │
  │  Result:      Full deliberation + weighted result stored on     │
  │               dedicated chain; notarized to LiquidVote → Verus     │
  │  Delegation:  ✓ Full transitive delegation supported            │
  │  Example:     "Shadow Parliament position on Bill C-59"         │
  │  Share:       ~20% of all democratic interactions               │
  │                                                                 │
  │  TIER 3: FORMAL REFERENDUM (ephemeral PBaaS chain with ZK)     │
  │  ──────────────────────────────────────────────────────         │
  │  Where:       Dedicated ephemeral PBaaS chain(s) with ZK ballot │
  │  Cost:        10,000 VRSC per chain launched                    │
  │  Privacy:     Full ZK secret ballot (zk-SNARK proofs)           │
  │  Use:         Binding referendums, elections, high-stakes votes  │
  │  Trigger:     SIGNIFICANCE THRESHOLD crossed in deliberation:   │
  │               ≥5% of eligible riding population participated    │
  │               in Tier 2 deliberation, AND ≥2/3 of participants  │
  │               vote to escalate to formal referendum              │
  │  OR:          Manually elevated by platform governance           │
  │               (e.g., national election — always Tier 3)         │
  │  Result:      Full cryptographic verifiability, 32-byte proof   │
  │               notarized to LiquidVote → Verus mainnet              │
  │  Delegation:  ✓ Full transitive delegation supported            │
  │  Example:     "National referendum on electoral reform"          │
  │  Share:       ~5% of all democratic interactions                │
  │                                                                 │
  └─────────────────────────────────────────────────────────────────┘

  KEY PRINCIPLE: No data exists off-chain. ALL three tiers commit
  to Verus fractal chains. The distributed PostgreSQL layer uses
  these chains as its storage layer (see §7), ensuring long-term
  recoverability and distributed archival. The differentiation
  between tiers is chain ARCHITECTURE (shared/dedicated/ephemeral)
  and voting MECHANISM (LF-tallied vs ZK secret ballot), not
  on-chain vs off-chain.
```

##### Chain-Sharing Heuristics: When Does a Client Need Its Own Chain?

Small-volume clients (small towns, riding associations, community organizations, early-stage GaaS customers) can share a persistent PBaaS chain without meaningful performance impact. The heuristic for when a client should migrate to a dedicated chain:

```
CHAIN-SHARING THRESHOLD HEURISTICS:

  A client SHOULD be assigned a dedicated persistent chain when
  ANY of the following are true:

  [H1] VOLUME:     > 200 active deliberations per month
       Rationale:  A shared chain at 60-second blocks produces
                   43,200 blocks/month. At ~50 tx/deliberation
                   (participants × actions), 200 deliberations =
                   ~10,000 tx/month = ~23% of block capacity.
                   Exceeding this risks crowding out other tenants.

  [H2] PARTICIPANTS: > 10,000 active monthly users
       Rationale:  Each active user generates ~5–20 tx/month
                   (signals, votes, suggestions). 10,000 users ×
                   10 avg tx = 100,000 tx/month = majority of
                   shared chain capacity.

  [H3] PRIVACY:    Client requires data isolation from other tenants
       Rationale:  Some organizations (e.g., political parties,
                   unions during contract negotiations) need
                   guaranteed data isolation. On a shared chain,
                   all data is visible to all chain participants.
                   A dedicated chain provides namespace isolation.

  [H4] SLA:        Client requires guaranteed throughput or latency
       Rationale:  Shared chains provide best-effort service. A
                   client that needs guaranteed performance during
                   peak voting events should have its own chain
                   with dedicated node capacity.

  [H5] REGULATORY: Jurisdiction requires data residency or special
                   handling that conflicts with shared infrastructure
       Rationale:  Municipal or provincial regulations may require
                   that governance data be stored on specific
                   infrastructure. A dedicated chain allows node
                   placement to be controlled.

  BELOW THESE THRESHOLDS: Client shares a multi-tenant persistent
  chain. Data is logically separated by VerusID namespace (e.g.,
  SmallTown.LiquidVote@ vs RidingAssoc.LiquidVote@) but physically
  cohabitates on the same chain.

  SHARED CHAIN PROVISIONING:
    ┌────────────────────────────────────────────────────────┐
    │  Shared Chain "LiquidVote-Community-West"                 │
    │                                                        │
    │  Tenants:                                              │
    │    ├── Lethbridge.LiquidVote (pop 60K, ~20 delibs/month) │
    │    ├── MedicineHat.LiquidVote (pop 65K, ~15 delibs/month)│
    │    ├── RedDeer-Riding.LiquidVote (~5 delibs/month)       │
    │    └── PinchCreek.LiquidVote (pop 1K, ~2 delibs/month)   │
    │                                                        │
    │  Total: ~42 deliberations/month = well within capacity │
    │  Chain launch cost: 10,000 VRSC (one-time, shared)     │
    │  Per-tenant cost: ~2,500 VRSC amortized (4 tenants)    │
    │  Migration trigger: any tenant crosses H1–H5           │
    └────────────────────────────────────────────────────────┘
```

**Cost impact of three-tier architecture (revised — all on-chain):**

```
BEFORE (every issue gets its own ephemeral chain):
  11,200 issues/year × 10,000 VRSC = 112,000,000 VRSC → $56M

AFTER (tiered, all on-chain):
  Tier 1 (75% = 8,400 issues):   On shared persistent chains
    Shared chain launches: ~20 chains × 10,000 = 200,000 VRSC (one-time)
    Ongoing: tx fees only → ~8,400 × 50 tx × 0.0001 = ~42 VRSC/year

  Tier 2 (20% = 2,240 issues):   On dedicated persistent chains
    Federal Shadow Parliament:    1 dedicated chain = 10,000 VRSC (one-time)
    13 provincial deliberation:   13 dedicated chains = 130,000 VRSC (one-time)
    50 major cities (Y5+):        GaaS-Gov funded (city pays)
    Subtotal LV-funded:           ~14 chains × 10,000 = 140,000 VRSC (one-time)

  Tier 3 (5%  = 560 issues):     Ephemeral chains launched per event
    560 × participation-scaled chains (see §8.11.2 for count)

  COST REDUCTION vs naive model: ~99.7% on Tier 1+2 annual cost.
  Tier 1+2 combined: ~340,000 VRSC one-time + negligible tx fees/year.
  The expensive action is Tier 3 ephemeral chain launches only.
```

**The significance threshold explained:** LiquidFeedback already implements quorum mechanics for initiatives and issues. These are not new concepts — they are core to the Schulze STV / liquid democracy model. The threshold for Tier 3 escalation leverages these existing mechanisms:

- **Initiative quorum:** A minimum number of supporters before an initiative advances to voting (already in LiquidFeedback)
- **Issue quorum:** A minimum voting participation level for the result to be valid (already in LiquidFeedback)
- **Escalation quorum (new for LiquidVote):** A Tier 2 result can be escalated to Tier 3 (formal on-chain referendum) when ≥5% of the riding's eligible population has participated in the deliberation AND a supermajority (≥2/3) votes to escalate. This ensures Tier 3 is reserved for issues with genuine broad interest, not fringe proposals.

The 5% threshold is a starting point. At full scale:
- 338 federal ridings × ~100K eligible voters each = ~33.8M
- 5% escalation threshold = ~5K participants per riding needed to trigger Tier 3
- This is achievable for genuinely significant issues but filters out low-interest deliberations
- The threshold can be tuned per jurisdiction (municipal thresholds would be different)

#### 8.11.2 Innovation 2: Participation-Scaled Chain Architecture

**The problem restated:** The §4.5 multi-chain referendum architecture requires 339 chains (one per riding + tally) because a national referendum must accommodate up to 30M voters simultaneously in a 12-hour window. But most governance events have far fewer participants:

- A Shadow Parliament vote might have 5,000–50,000 engaged participants (most via delegation)
- A provincial referendum in PEI has ~100,000 eligible voters
- A municipal vote in Lethbridge has ~60,000 eligible voters

These events do not need 339 parallel chains. The chain count should scale to **actual expected participation**, not worst-case national capacity.

```
PARTICIPATION-SCALED CHAIN FORMULA:

  chains_needed = max(1, ceil(expected_voters ÷ voters_per_chain))

  Where voters_per_chain = 50,000–100,000
  (Conservative estimate: a single PBaaS chain at 60-second blocks
   can process 86,400 tx/day; over 14 days = 1.2M tx capacity.
   At 3 tx/voter (register + vote + verify) = 400,000 voters/chain.
   Headroom factor 4×–8× gives 50,000–100,000 voters/chain.)

  EXAMPLES:

  Event Type                    | Expected Voters | Chains | Cost (VRSC)
  ──────────────────────────────|────────────────|────────|───────────
  National referendum (30M)     | 15–20M turnout | 339    | 3,390,000
  National election             | 15–20M turnout | 339    | 3,390,000
  Shadow Parliament Tier 3      | 5K–50K (deleg.)| 1–5    | 10,000–50,000
  Provincial referendum (ON)    | 500K–2M       | 10–40  | 100,000–400,000
  Provincial referendum (PEI)   | 30K–60K       | 1–2    | 10,000–20,000
  Municipal referendum (Calgary)| 100K–300K     | 3–6    | 30,000–60,000
  Municipal referendum (small)  | 5K–30K        | 1      | 10,000
  Riding association vote       | 500–5K        | 1      | 10,000
  ──────────────────────────────|────────────────|────────|───────────

  COST IMPACT: A Shadow Parliament formal vote costs 10,000–50,000
  VRSC (1–5 chains), NOT 3,390,000 VRSC (339 chains).
  That is a 67×–339× reduction per event.
```

**When to shard across ridings vs. use a single chain:** The riding-sharded model (§4.5) remains the design for national referendums and elections because:
1. Geographic isolation ensures fault tolerance (one chain goes down, 337 others continue)
2. Results are aggregated at the riding level anyway (Canada's electoral system)
3. 30M voters exceed single-chain capacity

For non-national events, a simpler architecture suffices:
- **1-chain events:** Single ephemeral chain, all voters connect directly. Suitable for <100K voters.
- **N-chain events:** Sharded by riding or zone, with tally chain. Required above ~100K expected voters.
- **The tally chain is needed only when N>1.** Single-chain events produce their result directly.

#### 8.11.3 Innovation 3: GaaS-Government (Stream 6)

**The problem restated:** §8.7.7 Scenario D requires 3,500 municipalities to each run governance votes. If LiquidVote funds all of these from its operating fund, the cost is $100M+ VRSC — impractical. But there is an alternative: **municipalities pay for their own governance chains**, just as private organizations do under GaaS (§8.10).

**The insight:** A municipality using LiquidVote is a *customer*, not a cost center. Cities already spend money on democratic processes:
- Elections Canada spends ~$40/voter per federal election
- Municipal elections cost cities $2–$15/voter  
- Town halls, public consultations, and engagement platforms have budgets
- Digital engagement tools (e.g., Citizen Lab, Bang the Table) cost $50K–$500K/year

LiquidVote offers municipalities a governed-by-citizens platform at a fraction of these costs. The city pays for its chain launches; LiquidVote provides the platform, the infrastructure orchestration, and the voter experience.

**GaaS-Government is architecturally identical to GaaS-Private (§8.10):** The municipality gets its own PBaaS chain namespace, its own voters use their VerusIDs, and the chain is completely isolated from other jurisdictions. The only difference is the customer type and the value proposition.

```
GaaS-GOVERNMENT PRICING (Stream 6):

  Tier           | Population  | Annual Fee | Per-Event  | Includes
  ───────────────|────────────|───────────|────────────|──────────────
  Small Town     | <10K       | $3K–8K    | $1K–3K    | 1 chain, shared nodes
  Mid-City       | 10K–100K   | $10K–30K  | $3K–8K    | 1–3 chains, managed nodes
  Major City     | 100K–500K  | $30K–80K  | $8K–20K   | Multi-chain, dedicated nodes
  Metro          | 500K+      | $80K–200K | $20K–50K  | Full sharding, SLA, dedicated team

  CHAIN LAUNCH COSTS: Included in per-event fee (city pays, not LV op fund)
  PLATFORM: Same LiquidVote + LiquidFeedback stack (all three tiers)
  IDENTITY: Citizens use their VerusIDs (same ID across all jurisdictions)
  SECRET BALLOT: Full ZK capability on Tier 3 votes

  VALUE PROPOSITION TO CITY:
  - Cheaper than traditional elections ($3K vs $100K+ for municipal election)
  - Continuous citizen engagement (not just election day every 4 years)
  - Provable results (blockchain-verified, not trust-me-bro vote counting)
  - No vendor lock-in (open source, data owned by city, exportable)
  - Cross-jurisdictional identity (citizens already onboarded from federal use)
```

**Revenue projection — GaaS-Government:**

```
ADOPTION SCENARIOS:

  Year 3 (early pilots):
    5 cities × $15K avg = $75K/year
    Most likely: 2–3 progressive cities + 2–3 small towns
    Conservative: $45K    Optimistic: $150K

  Year 5 (growth):
    30 cities × $25K avg = $750K/year
    Mix of small/mid/major cities across provinces
    Conservative: $300K   Optimistic: $1.5M

  Year 7+ (maturity):
    200 cities × $30K avg = $6M/year
    At 200 of 3,500 municipalities = 5.7% adoption
    Conservative: $2M     Optimistic: $10M+

  FLYWHEEL: As citizens use LiquidVote for federal Shadow Parliament,
  they expect the same tool for municipal governance. Demand comes
  from citizens, not from top-down sales. Cities adopt because their
  residents are already onboarded.
```

**Guardrail — government as customer, not funder:**

A municipality using GaaS-Government is purchasing a product, not funding the platform. The critical distinction:

| | Government Grant (rejected) | GaaS-Government (adopted) |
|---|---|---|
| Relationship | Funder → recipient | Customer → vendor |
| Conditions | Strings attached (reporting, scope) | Standard service agreement |
| Influence on platform | Could dictate features/priorities | None — same product for all clients |
| Data access | Could demand access to other data | Only their own chain data |
| Independence | Compromised | Preserved |
| Economic model | Dependency | Market revenue |

**Stream 6 is not government funding — it is government purchasing.** A city buying LiquidVote is no different from a city buying Microsoft 365 or Google Workspace. The vendor's independence is not compromised by having government customers.

#### 8.11.4 Revised Scenario Analysis

Applying all three innovations together:

```
┌─────────────────────────────────────────────────────────────────────────┐
│  SCENARIO A (PILOT — Y1–Y2)                                            │
│                                                                         │
│  Events:                                                                │
│    1 national referendum (Tier 3):     339 chains (ephemeral)           │
│    Shadow Parliament (Tier 2):         1 persistent chain (one-time)   │
│    20 Shadow Parliament Tier 3 votes:  20 × 3 chains = 60 chains      │
│    2 municipal pilot votes (Tier 3):   2 × 1 chain = 2 chains         │
│    Shared Tier 1 chains:               5 shared persistent (one-time)  │
│    ──────────────────────────────────────────────                       │
│    Total ephemeral chains: ~401                                         │
│    Total persistent chains: 6 (one-time: 60,000 VRSC)                  │
│    Cost: 401 × 10,000 + 60,000 = 4,070,000 VRSC                       │
│                                                                         │
│  Revenue:                                                               │
│    Streams 1–5 (existing model): $318K–$1,671K                         │
│    Stream 6 (GaaS-Gov, 2 pilot cities): $6K–$30K                      │
│    TOTAL: $324K–$1,701K                                                 │
│                                                                         │
│  If VRSC-denominated: 401 × 20,240 = +8.1M VRSC net                   │
│    (chain launches become profit, not cost)                             │
│    Persistent chains also generate ongoing block rewards                │
│                                                                         │
│  VERDICT: ✅ ACHIEVABLE — virtually identical to original model.       │
│  Persistent chain one-time cost (60K VRSC) is negligible.              │
│  LIKELIHOOD: 60–70% (unchanged)                                        │
│                                                                         │
├─────────────────────────────────────────────────────────────────────────┤
│  SCENARIO B (GROWTH — Y3–Y5)                                           │
│                                                                         │
│  Events:                                                                │
│    2 federal events (referendum + election):  678 chains                │
│    Shadow Parliament Tier 3 (5% of ~500 bills):                        │
│      25 issues × 3 chains avg = 75 chains                              │
│    4 provincial Tier 3 events:                                          │
│      ON (20 chains), AB (15), BC (15), QC (20) = 70 chains             │
│    20 municipal Tier 3 events (GaaS-Gov funded):   0 chains (city pays)│
│    ──────────────────────────────────────────────                       │
│    Total LV-funded chains: ~823                                         │
│    Cost: 823 × 10,000 = 8,230,000 VRSC                                 │
│                                                                         │
│  Revenue:                                                               │
│    Stream 1 (treasury, 823 chains): $249K                              │
│    Stream 2 (LiquidVote staking):      $30K–$100K                         │
│    Stream 3 (mining pool):          $73K–$146K                         │
│    Stream 4 (GaaS-Private, 5–8 orgs): $165K–$600K                     │
│    Stream 5 (grants, diminishing):  $25K–$100K                         │
│    Stream 6 (GaaS-Gov, 5 cities):   $45K–$150K                        │
│    TOTAL: $587K–$1,345K                                                 │
│                                                                         │
│  Operating cost: ~$500K (300+ nodes, 3–5 engineers)                    │
│                                                                         │
│  If VRSC-denominated: 823 × 20,240 = +16.7M VRSC net                  │
│                                                                         │
│  VERDICT: ✅ SELF-SUSTAINING at conservative projections.              │
│  LIKELIHOOD: 50–65% — improved from 50–60% by GaaS-Gov revenue        │
│                                                                         │
├─────────────────────────────────────────────────────────────────────────┤
│  SCENARIO C (MATURITY — Y5+, 50 cities)                                │
│                                                                         │
│  Events:                                                                │
│    2 federal events:                     678 chains (LV-funded)        │
│    Shadow Parliament Tier 3              200 × 3 = 600 chains (LV)    │
│      (5% of ~4,000 federal+provincial bills)                           │
│    6 provincial Tier 3 events:           6 × 40 avg = 240 chains (LV) │
│    50 city Tier 3 events:                0 chains (GaaS-Gov funded)    │
│    200 community/riding association:     200 × 1 = 200 chains (LV)    │
│    ──────────────────────────────────────────────                       │
│    Total LV-funded chains: ~1,718                                       │
│    Total GaaS-Gov chains: ~1,000 (funded by cities)                    │
│    Cost to LV: 1,718 × 10,000 = 17,180,000 VRSC                       │
│                                                                         │
│  Revenue:                                                               │
│    Stream 1 (treasury, 1,718 LV chains):  $519K                       │
│    Stream 2 (LiquidVote staking):            $50K–$150K                   │
│    Stream 3 (mining pool, 2K devices):    $146K–$292K                  │
│    Stream 4 (GaaS-Private, 10–15 orgs):   $300K–$1.5M                 │
│    Stream 5 (grants):                     $0–$50K (nearly phased out)  │
│    Stream 6 (GaaS-Gov, 30 cities):        $300K–$1.5M                  │
│    TOTAL: $1,315K–$4,011K                                               │
│                                                                         │
│  Operating cost: $740K–$1.5M (500+ nodes, full team, multi-level ops)  │
│                                                                         │
│  If VRSC-denominated: 1,718 × 20,240 = +34.8M VRSC net (LV only)     │
│                                                                         │
│  VERDICT: ✅ STRONGLY SELF-SUSTAINING even at conservative end.        │
│  GaaS-Gov alone can cover $300K–$1.5M of operating costs.              │
│  LIKELIHOOD: 35–50% — improved from 30–40% by two innovations          │
│                                                                         │
├─────────────────────────────────────────────────────────────────────────┤
│  SCENARIO D (AMBITIOUS — Y7+, 200+ cities)                             │
│                                                                         │
│  Events:                                                                │
│    Federal + Shadow Parliament:          ~1,278 chains (LV-funded)     │
│    Provincial events:                    ~500 chains (LV-funded)       │
│    200 cities (GaaS-Gov funded):         ~4,000 chains (city-funded)   │
│    Community/riding:                     ~500 chains (LV-funded)       │
│    ──────────────────────────────────────────────                       │
│    Total LV-funded chains: ~2,278                                       │
│    Total GaaS-Gov chains: ~4,000 (funded by cities)                    │
│    Cost to LV: 2,278 × 10,000 = 22,780,000 VRSC                       │
│                                                                         │
│  Revenue:                                                               │
│    Stream 1 (treasury, 2,278 LV chains):  $688K                       │
│    Stream 2 (LiquidVote staking):            $80K–$200K                   │
│    Stream 3 (mining pool, 5K devices):    $365K–$730K                  │
│    Stream 4 (GaaS-Private, 15–25 orgs):   $500K–$3M                   │
│    Stream 5 (grants):                     $0 (fully phased out)        │
│    Stream 6 (GaaS-Gov, 100–200 cities):   $1M–$6M                     │
│    TOTAL: $2,633K–$10,618K                                              │
│                                                                         │
│  Operating cost: $2M–$4M (1,000+ nodes, 10+ engineers, multi-level)   │
│                                                                         │
│  If VRSC-denominated: 2,278 × 20,240 = +46.1M VRSC net (LV only)     │
│                                                                         │
│  VERDICT: ✅ ACHIEVABLE — the "impossible" scenario becomes viable.    │
│  GaaS-Gov is the dominant revenue stream ($1M–$6M).                    │
│  Municipal chains are self-funded by the cities, not LV.               │
│  LIKELIHOOD: 15–30% — improved from <10%, still ambitious              │
│  (depends on GaaS-Gov market traction, not technical feasibility)      │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

**Comparison: Before vs After three innovations:**

| Metric | Before (§8.7.7) | After (§8.11) | Change |
|--------|-----------------|---------------|--------|
| Scenario A chains (LV-funded) | 350 | 401 | ~same |
| Scenario B chains (LV-funded) | 1,183 | 823 | -30% |
| Scenario C chains (LV-funded) | 2,542 | 1,718 | -32% |
| Scenario D chains (LV-funded) | 20,042 | 2,278 | **-89%** |
| Municipal chains funding | LV operating fund | Cities pay (GaaS-Gov) | Cost → revenue |
| Shadow Parliament annual cost | $56M (worst case) | ~340K VRSC one-time + tx fees (Tier 1+2) + Tier 3 ephemeral | **~99.7% reduction** |
| Revenue streams | 5 | 6 (+ GaaS-Gov) | New $1M–$6M stream |
| Scenario D verdict | "Impractical" | "Ambitious but achievable" | Structural fix |

#### 8.11.5 The VRSC-Denominated Chain Lever (Amplifier)

The three innovations above make the model viable WITHOUT resolving the VRSC-denominated chain decision (TBD #31). But if resolved favorably, the economics improve dramatically:

```
VRSC-DENOMINATED CHAIN ECONOMICS (recap from §8.7.7):

  Per chain:
    Launch cost:      10,000 VRSC
    Block rewards:    20,160 blocks × 10 VRSC = 201,600 VRSC total
    15% treasury:     30,240 VRSC → operating fund
    80% stakers:      161,280 VRSC → voter-stakers (participation incentive)
    5% content:       10,080 VRSC → content creators

    NET to operating fund: +20,240 VRSC per chain (3× return)

  At scale (Scenario C, 1,718 LV-funded chains):
    Treasury income: 1,718 × 30,240 = 51,952,320 VRSC
    Launch cost:     1,718 × 10,000 = 17,180,000 VRSC
    NET:             +34,772,320 VRSC
    At $0.50/VRSC:   +$17.4M net income from chain launches alone

  CONSEQUENCE: If VRSC-denominated chains work as modeled, chain
  launches are not a cost — they are an investment with 3× return.
  More governance activity generates MORE revenue.

  THIS IS THE P0 DECISION: It transforms the entire funding model
  from "carefully balanced" to "structurally profitable."
```

**Conservative analysis (VRSC-denominated chains do NOT work):**

Even without this lever, the three innovations create a viable model:

| Scenario | LV Chain Cost | Revenue (6 streams, no VRSC lever) | Operating Cost | Surplus/Deficit |
|----------|--------------|-----------------------------------|----------------|-----------------|
| A | 4.0M VRSC ($2.0M) | $324K–$1.7M | $320K | +$4K to +$1.4M |
| B | 8.2M VRSC ($4.1M) | $587K–$1.3M | $500K | +$87K to +$845K |
| C | 17.2M VRSC ($8.6M) | $1.3M–$4.0M | $740K–$1.5M | +$575K to +$2.5M |
| D | 22.8M VRSC ($11.4M) | $2.6M–$10.6M | $2M–$4M | +$633K to +$6.6M |

**Critical distinction:** The "LV Chain Cost" column represents the VRSC needed in the operating fund to *launch* chains, not an ongoing cash expense. If VRSC-denominated chains work, this cost is fully recovered (3×). If not, it represents locked capital that generates revenue through treasury allocations (partial recovery via Stream 1). The operating fund must be capitalized with sufficient VRSC to cover chain launches — this is the **bootstrap capital requirement**, distinct from annual operating cost.

**Bootstrap capital requirement:**

| Scenario | VRSC Needed in Op Fund | At $0.50/VRSC | Source |
|----------|----------------------|---------------|--------|
| A | ~4M VRSC | $2M | Grants + early GaaS (Y0–Y2 bootstrap) |
| B | ~8M VRSC | $4M | Accumulated from Scenario A operations |
| C | ~17M VRSC | $8.5M | Accumulated + GaaS-Gov client pre-payments |
| D | ~23M VRSC | $11.5M | Accumulated; city chains funded by cities |

Each scenario's capital requirement builds on the previous scenario. Scenario A's operating surplus (especially if VRSC-denominated) generates the capital needed for Scenario B, and so on. The model is designed to **compound**, not to require a large upfront capitalization.

#### 8.11.6 Revised Revenue Model: Six Streams

Adding GaaS-Government as Stream 6, the complete revenue model becomes:

```
┌─────────────────────────────────────────────────────────────────────┐
│              LiquidVote Revenue Model v2 (6 Streams)                │
│                                                                     │
│  STREAM 1: VOTING CHAIN TREASURY ALLOCATIONS                       │
│    Source:  15% of block rewards on all LV-launched chains          │
│    Y3:     $106K–$249K        Y5+: $519K–$688K                     │
│    Scale:  Grows with chain count (improved by three-tier model)    │
│                                                                     │
│  STREAM 2: LiquidVote CHAIN STAKING REVENUE                           │
│    Source:  LiquidVote persistent chain 24/7                           │
│    Y3:     $30K–$100K         Y5+: $50K–$200K                      │
│    Scale:  Grows with VRSC price and staked balance                 │
│                                                                     │
│  STREAM 3: DEDICATED MINING POOL                                    │
│    Source:  LiquidVote-operated pool (2% fee + voluntary 18%)       │
│    Y3:     $73K–$146K         Y5+: $146K–$730K                     │
│    Scale:  Grows with mining device count                           │
│                                                                     │
│  STREAM 4: GaaS-PRIVATE (unions, parties, corps, NGOs)              │
│    Source:  Private organizations on their own PBaaS chains         │
│    Y3:     $115K–$600K        Y5+: $300K–$3M                       │
│    Scale:  Grows with organizational adoption                       │
│                                                                     │
│  STREAM 5: GRANTS & COMMUNITY FUNDING (bridge only)                 │
│    Source:  Civic tech grants, Verus fund, donations                │
│    Y1–Y2:  $50K–$300K         Y5+: $0 (phased out)                 │
│    Scale:  Intentionally diminishes                                 │
│                                                                     │
│  STREAM 6: GaaS-GOVERNMENT (municipalities, provinces)     ← NEW   │
│    Source:  Cities/provinces paying for citizen governance infra     │
│    Y3:     $45K–$150K         Y5+: $300K–$6M                       │
│    Scale:  Grows with municipal adoption (3,500 addressable market) │
│    Note:   Government as CUSTOMER (purchasing), not FUNDER (grant)  │
│            Same isolation guarantees as GaaS-Private (§8.10)        │
│                                                                     │
│  TOTAL REVENUE (YEAR 3):   $369K–$1,245K  (cons. to optimistic)    │
│  TOTAL REVENUE (YEAR 5+):  $1,315K–$10.6M (scales with adoption)   │
│                                                                     │
│  OPERATING COST (YEAR 3):  $320K–$500K                              │
│  OPERATING COST (YEAR 5+): $740K–$4M (scales with platform scope)   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

#### 8.11.7 Summary: What It Takes to Complete the Financial Plan

The financial plan is complete and scalable when all of the following hold:

```
STRUCTURAL PREREQUISITES:

  [1] THREE-TIER VOTING is implemented (§8.11.1)
      → All data on-chain (shared, dedicated, or ephemeral chains)
      → Cost differentiation via shared vs dedicated vs ephemeral chains
      → Chain-sharing heuristics determine tenant placement
      → Requires: LiquidFeedback quorum integration, shared chain
         provisioning, tenant-to-chain assignment, escalation workflow
      → Complexity: MODERATE — chain mechanics exist; heuristic tuning needed

  [2] PARTICIPATION-SCALED CHAINS are the default (§8.11.2)
      → 67×–339× cost reduction on non-national events
      → Requires: chain orchestrator that sizes the fleet to expected turnout
      → Complexity: LOW — it is simpler than the 339-chain sharded model

  [3] GaaS-GOVERNMENT achieves moderate traction (§8.11.3)
      → Municipal chains funded by cities, not LV operating fund
      → 30 cities at $25K avg = $750K/year (covers Scenario C operating cost)
      → Requires: sales/BD capacity, municipal procurement cycle navigation
      → Complexity: HIGH (business development, not technology)

  P0 DECISION (amplifier, not blocker):

  [4] VRSC-DENOMINATED CHAINS resolved with Verus team (TBD #31)
      → If YES: every chain launch is 3× net positive — model is structurally
         profitable at all scales, bootstrap capital requirements shrink
      → If NO: model still works (innovations 1–3 are sufficient) but
         requires larger operating fund capitalization and more GaaS revenue
      → This is the SINGLE MOST IMPACTFUL open question

  BUSINESS DEVELOPMENT PREREQUISITES:

  [5] GaaS-PRIVATE reaches 5+ paying organizations by Y3
      → $115K+ annual revenue — closes the Scenario A/B gap
      → Blain Cellars's UCP/PPC pitch is a concrete lead

  [6] MINING POOL reaches 500+ dedicated devices by Y3
      → $73K+ annual revenue from pool fees
      → Requires community building, CellHasher documentation

  [7] GRANT BRIDGE delivers $100K+ in Y1–Y2
      → Seeds the operating fund for first Tier 3 events
      → Targets: Knight Foundation, Mozilla, CIRA, Verus community fund
```

**The financial plan is no longer incomplete.** With three-tier voting (all on-chain: shared persistent, dedicated persistent, and ephemeral chains), participation-scaled chains, and GaaS-Government, the model scales from Scenario A through Scenario D without structural breaks. All deliberation and voting data is committed to Verus fractal chains — ensuring long-term recoverability and distributed archival — while chain-sharing heuristics keep costs manageable for small-volume clients. The VRSC-denominated chain decision amplifies the model but is not required for viability. The remaining challenge is execution — particularly GaaS business development — not architecture.

> Source: Financial model gap analysis (§8.7.7), Verus PBaaS chain mechanics (Monkins deep-dive, WS29), LiquidFeedback quorum documentation, Canada municipal governance data (Statistics Canada, FCM), municipal election cost benchmarks (Elections Canada, Ontario Municipal Affairs)

---

## 9. Accessibility Design

### 9.1 Paper-Based ZKP Voting

**Concept for maximum accessibility:** Generate paper ballots with ZK proofs for users unable to use digital systems.

```
PAPER ZKP PROCESS (conceptual):
  1. Voter arrives at physical polling station
  2. Station operator verifies identity (VerusID on station computer)
  3. System generates unique ballot with embedded ZK commitment
  4. Voter marks ballot by hand
  5. Ballot scanned → ZK proof generated → submitted to chain
  6. Paper ballot archived for audit
```
> Source: #🧐︱research, LukaBloomRox, Sep 2023

### 9.2 Digital Accessibility Requirements

| Requirement | Standard | Implementation |
|-------------|----------|----------------|
| Screen reader support | WCAG 2.1 AA / AODA | Angular ARIA directives |
| Keyboard navigation | WCAG 2.1 AA / AODA | Focus management, skip links |
| Color contrast | WCAG 2.1 AA / AODA | High-contrast theme option |
| Language support | Bilingual (en/fr) | Angular i18n, all UI translatable |
| Font scaling | WCAG 2.1 AA / AODA | Relative units (rem/em) |
| Cognitive load | Plain language | Reading level ≤ Grade 8 |
| Descriptive audio | WCAG 2.1 AA | Auto-generated for all video content |
| Closed captioning | WCAG 2.1 AA | AI-rendered via Synthesia/HeyGen pipeline |
| Sign language | WCAG 3.0 aspiration | Signapse AI avatar integration |
| Cognitive simplification | AODA | Auto-simplified content triggered by medical badge on VerusID |

**Regulatory compliance:** WCAG 2.1 AA is the baseline. The project aspires toward WCAG 3.0 as the W3C specification matures. For Ontario deployments, AODA (Accessibility for Ontarians with Disabilities Act) and its Integrated Accessibility Standards Regulation (IASR) are mandatory.

> Source: #⌨︱software-dev, Nov 2022; #governance, LukaBloomRox, Jul 2022; #⬜︱macro-ideas, Jul 2023

### 9.3 Last-Mile Voting: Mobile Election Officers

**Concept:** Bring the voting infrastructure to housebound, shut-in, or disabled voters who cannot travel to a polling station.

```
MOBILE ELECTION OFFICER PROCESS (conceptual):
  1. Officer travels to voter (home, hospital, nursing home, care facility)
  2. Officer carries SECURE OFFLINE VOTING KIT:
     - Air-gapped, tamper-proof tablet or offline voting machine
     - NFC/QR-based verifiable credential scanner
     - Printer for cryptographically sealed paper ballot
  3. Voter authenticates via pre-issued VC (QR code, NFC card, or crypto key)
  4. Voting machine locally verifies credential WITHOUT internet connection
  5. Voter casts vote → ballot is:
     a. Printed and placed in sealed tamper-evident envelope, OR
     b. Cryptographically committed and stored digitally for later batch submission
  6. Officer transports sealed ballots to verification center
  7. Two-party chain-of-custody verification at every handoff
```

**Security constraints:**
- Officers MUST NOT see or be able to alter the vote
- Ballots MUST be cryptographically sealed before leaving voter's hands
- Officers handle only sealed ballots without access to contents
- Tamper-evident physical seals + QR-code tracking on all transported ballots
- Bipartisan or independently monitored officers
- Vote verification period for voters to confirm integrity before final tallying

> Source: #⬜︱macro-ideas, LukaBloomRox, Feb 2025

### 9.4 Tangible Verifiable Digital Credentials (VDCs)

**Concept:** Verus VDCs encoded into physical objects for users who lack smartphones or have disabilities.

| Format | Description | Durability | Target Users |
|--------|-------------|------------|--------------|
| **Metal plate + QR** | VerusID etched on stainless steel | Fireproof, waterproof, decades | All non-tech users |
| **NFC card** | Tap-to-verify, RFID/Faraday pouch | High | Blind, motor impaired |
| **Printed QR + passphrase** | Paper in safe or wallet | Medium | Budget-conscious |
| **Wearable (bracelet/ring)** | Fingerprint or voice auth | High | Quadriplegic, cognitively impaired |
| **Braille card** | Embossed credential info | High | Blind voters |

**Disability-specific accommodations:**

| Disability | Barrier | VDC Solution |
|------------|---------|--------------|
| Mobility limitations | Cannot travel for in-person verification | Remote VDC verification from home |
| Visual impairments | Text IDs unreadable | NFC card + voice assistant readback |
| Fine motor impairments (Parkinson's, arthritis, quadriplegia) | Manual handling, signatures | Wearable tap-to-verify (bracelet/ring/badge) |
| Cognitive disabilities | Multi-step processes, PINs | Single tangible scannable VDC |
| Neurodivergent needs | Bureaucratic processes stressful | Pre-issued, simple, permanent credential |
| Memory issues (dementia) | Cannot remember credentials | Durable permanent wearable or metal plate |

**Security considerations:**
- Lost VDC recovery via biometric verification or secure recovery phrase
- Multi-factor authentication (secondary PIN)
- Credential expiration to prevent misuse of lost credentials
- Dynamic QR codes that refresh (for non-metal formats)
- Secure chip (EMV-style) prevents cloning on NFC cards

> Source: #⬜︱macro-ideas, LukaBloomRox, Feb 2025

### 9.5 Multi-Channel Vote Verification

**Concept:** Every voter — regardless of technology access, mobility, or disability — MUST be able to verify their vote was cast, included, and counted correctly through at least one of these channels:

```
VERIFICATION CHANNELS:
  ┌─────────────────────────────────────────────────────────────┐
  │  1. Physical receipt    — Tracking # + cryptographic hash   │
  │  2. Community kiosk     — Library, community center, gov't  │
  │  3. Mail notification   — Tracking # + instructions         │
  │  4. Public vote ledger  — Gov't buildings, newspapers       │
  │  5. Telephone hotline   — Voice verification via tracking # │
  │  6. Trusted proxy       — Family, advocate, or observer     │
  │  7. Home visit          — Officials bring printed ledger    │
  │  8. Braille/large print — Embossed or oversized receipts    │
  │  9. Audio verification  — Dedicated phone line              │
  └─────────────────────────────────────────────────────────────┘
```

**What the voter can verify:**
1. ✅ Vote was **cast as intended** (no alteration before submission)
2. ✅ Vote was **included in the final tally** (not lost or dropped)
3. ✅ Vote was **counted in the correct category** (not miscounted)

**Privacy guarantees:** No personal details are linked to verification — only anonymous tracking numbers. The tracking number confirms inclusion, not selection, preventing coercion.

> Source: #⬜︱macro-ideas, LukaBloomRox and Blain Cellars, Feb 2025

### 9.6 Assisted Voting Threat Model

| Threat | Attack Vector | Mitigation |
|--------|--------------|------------|
| **Voter coercion / vote selling** | Receipt used as proof of vote selection | Receipt-free cryptographic commitments; tracking # confirms inclusion not selection |
| **Fake/sock puppet votes** | Fraudulent credentials for fake/deceased voters | ZKP liveness proof; regular voter roll audits; credential = 1 vote maximum |
| **Election official tampering** | Officials create extra credentials or swap ballots | Decentralized multi-party oversight; public ledger; cryptographic E2E verification |
| **Credential theft** | Stolen QR/NFC used to impersonate voter | MFA (biometric + PIN); one-time-use credentials; tamper-resistant smart cards |
| **Tampered assisted collection** | Mobile officer alters ballots in transit | Voter-generated ZKP commitments before handoff; 2-party chain of custody |
| **Blockchain manipulation** | 51% attack on vote chain | Decentralized validation; redundant physical verification; PBaaS chain per vote |
| **Fake ballot injection** | Mass-produced forged paper ballots | Cryptographic commitment validation; vote count ≤ credential count |
| **De-anonymization** | Cross-referencing tracking #s with public records | Decoy votes & mix networks; public tally without individual vote linking |

> Source: #⬜︱macro-ideas, LukaBloomRox, Feb 2025

---

## 10. Security Design

> **Whitepaper reference:** [WHITEPAPER.md §15 — Security & Resilience](WHITEPAPER.md#15-security--resilience)

The whitepaper defines the attack surface philosophy (§15.1), threat model (§15.2), and trust boundaries (§15.3) at a high level. This section provides design-level detail on how each security property is achieved.

### 10.1 Attack Surface Minimization Principle

```
DESIGN RULE: For every security-critical operation, ask:
  "Is there a Verus L1 primitive that handles this natively?"

  IF YES → Use the primitive. Do not wrap, extend, or reimplement.
  IF NO  → Document why application logic is required.
           Ensure it operates on chain-backed data with WORM semantics.
           Flag for independent security audit.

RATIONALE (Toutonghi, "Smart Transactions vs Smart Contracts", Jul 2023):
  "Ethereum's model... leaves building critical primitives as someone
  else's problem — creating billions of dollars of value lost to
  re-entrancy, flash loan, and bridge exploits."

  Verus model: "all inputs, outputs, cross-chain imports, and even
  conversions are validated... by consensus."
```

**Mapping of security-critical operations to Verus primitives:**

| Operation | Verus L1 Primitive | Application Logic Required? |
|-----------|-------------------|----------------------------|
| Voter identity | VerusID (self-sovereign, revocable, multisig) | No — native |
| Vote casting | On-chain transaction (ZK or open ballot) | No — native |
| Vote tallying | Schulze computation on decrypted chain data | Yes — tally algorithm is app-level, but inputs are chain-native |
| Delegation | On-chain delegation transaction | No — native |
| Cross-chain verification | 32-byte notarization (auto-notarization between PBaaS chains) | No — native |
| Currency / staking | Protocol-level currency, PoS consensus | No — native |
| Key recovery | VerusID multisig + vaulting + revocation | No — native |
| Deliberation content | Chain-backed PostgreSQL (WLC consensus, WORM) | Yes — SQL interface over chain storage |

### 10.2 Per-Subsystem Threat Design

#### 10.2.1 Identity (§1)

```
THREAT: Sybil attack — adversary creates multiple fake identities to multiply votes

DEFENSE LAYERS:
  1. VerusID uniqueness (L1 primitive — one ID per name, globally unique)
  2. Multi-tier KYC badges on VerusID:
     - Tier 1: Email/phone (low trust, deliberation only)
     - Tier 2: Government ID verification via KYC partner (voting eligible)
     - Tier 3: In-person biometric (highest trust, election officer roles)
  3. Namespace authority (LiquidVote@) controls badge issuance
  4. One-person-one-vote enforced at chain level: one ballot tx per VerusID per issue

ATTACK COST: Adversary must obtain multiple government-verified identities.
  This is identity fraud — a criminal offense with existing legal deterrents.

REMAINING GAP: KYC partner trust — if a KYC partner is compromised, false
  attestations could be issued. Mitigation: multi-partner verification for
  high-stakes elections (require Tier 3 from two independent sources).
```

#### 10.2.2 Voting (§4)

```
THREAT: Vote manipulation via 51% attack on ephemeral voting chain

DEFENSE LAYERS:
  1. Verus PoP consensus: 50% PoW (CPU-mineable) + 50% PoS (voter-stakers)
  2. Auto-notarization to LiquidVote parent chain (tamper-evident checkpoint)
  3. Notary witnesses can only agree or disagree — cannot create false state
  4. On ephemeral chains with worthless native tokens:
     ONLY incentive to attack = vote manipulation (no financial reward)
  5. Cost of 51% attack must exceed value of manipulating one riding's result
     (attacker must control 51% of BOTH hashrate AND stakeweight simultaneously)

THREAT: Vote privacy breach — linking voter identity to ballot content

DEFENSE LAYERS:
  1. ZK-SNARK ballot: proves eligibility without revealing identity
  2. No central log mapping voter→ballot (metadata minimization)
  3. Threshold decryption: ballots encrypted until tally (no single party can decrypt)
  4. Decoy ballot mechanism (TBD): voter can show a fake ballot under coercion
```

#### 10.2.3 Data Persistence (§7)

```
THREAT: Database tampering — adversary modifies deliberation records

DEFENSE LAYERS:
  1. Chain-backed PostgreSQL with WLC (Write-Lock-Commit) consensus
  2. WORM semantics: data is write-once, read-many (no UPDATE, no DELETE)
  3. Merkle proofs over database state
  4. 32-byte proof points anchored to LiquidVote chain (independently verifiable)
  5. Archived database + proof point = complete auditability even after chain abandonment

DESIGN PRINCIPLE (§7.0): "No data shall exist off-chain."
  Verus IS the voting storage layer (native: identity, voting, delegation).
  Chain-backed PG IS the deliberation storage layer (initiatives, metadata).
  Both are on-chain. Both are independently verifiable.
```

#### 10.2.4 Infrastructure (§8.4)

```
THREAT: State-level censorship — government seizes nodes to shut down platform

DEFENSE: Quantified in §8.4.2 (LiquidVote Threat Analysis):
  - 10 nodes: trivially vulnerable
  - 50 nodes / 8 provinces: costly but feasible
  - 200 nodes / 10 provinces + international: politically impractical
  - 1,000+ nodes: effectively unstoppable

TARGET: 200+ nodes by production launch (Phase 5).
  No single province holds >30% of nodes.
  International nodes outside Canadian jurisdiction as permanent fallback.
```

#### 10.2.5 Economic (§8.7.2a)

```
THREAT: Financial incentive to attack voting chains

THIS IS THE CURRENCY DELIBERATION (§8.7.2a):
  - Option A (own token): worthless token → only vote-manipulation incentive
  - Option B (VRSC): real money on chain → dual incentive (votes + theft)
  - Option C (hybrid): per-chain configuration

STATUS: OPEN — awaiting Verus community input (March 2026).
  The security-optimal choice is Option A (worthless token) because it
  eliminates financial attack incentive entirely. The economic-optimal
  choice is Option B (3× ROI per chain launch). The tension between
  these is the core of the deliberation.
```

### 10.3 Trust Boundary Diagram

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily': 'Arial, sans-serif', 'fontSize': '13px', 'fontWeight': 'normal'}}}%%
flowchart TD
    subgraph L1["Verus L1 Consensus (Root of Trust)"]
        ID["VerusID<br/>Self-Sovereign Identity"]
        VOTE["On-Chain Voting<br/>ZK Ballot Transactions"]
        NOTA["Auto-Notarization<br/>32-byte Proof Points"]
        CURR["Protocol-Level Currency<br/>Staking & Rewards"]
    end

    subgraph NS["Namespace Authority"]
        LV["LiquidVote@<br/>Credential Issuance<br/>(multisig + vault)"]
    end

    subgraph KYC["KYC Partners"]
        K1["Government ID<br/>Verification"]
        K2["Biometric<br/>Liveness"]
    end

    subgraph APP["Application Layer (Non-Security-Critical)"]
        DELIB["Deliberation UX"]
        LEARN["Learning &<br/>Gamification"]
        VIZ["Delegation<br/>Visualization"]
    end

    subgraph DATA["Chain-Backed Database (WORM Semantics)"]
        PG["Distributed PostgreSQL<br/>WLC Consensus"]
    end

    L1 -->|"secures"| NS
    L1 -->|"anchors"| DATA
    KYC -->|"attests to"| NS
    NS -->|"issues credentials via"| ID
    APP -->|"reads/writes"| DATA
    VOTE -->|"proven by"| NOTA
    PG -->|"Merkle-proven by"| NOTA

    style L1 fill:#34a87066,stroke:#1e88508C,stroke-width:2px
    style NS fill:#4a90d966,stroke:#2c6cb08C,stroke-width:2px
    style KYC fill:#e8a83866,stroke:#c088288C,stroke-width:2px
    style APP fill:#5a7a9066,stroke:#3e5e748C,stroke-width:2px
    style DATA fill:#8e6aad66,stroke:#6e4a8d8C,stroke-width:2px

    classDef l1 fill:#34a870,stroke:#1e8850,stroke-width:2px
    classDef ns fill:#4a90d9,stroke:#2c6cb0,stroke-width:2px
    classDef kyc fill:#e8a838,stroke:#c08828,stroke-width:2px
    classDef app fill:#5a7a90,stroke:#3e5e74,stroke-width:2px
    classDef data fill:#8e6aad,stroke:#6e4a8d,stroke-width:2px

    class ID,VOTE,NOTA,CURR l1
    class LV ns
    class K1,K2 kyc
    class DELIB,LEARN,VIZ app
    class PG data

    linkStyle 0 stroke:#34a870,stroke-width:2px
    linkStyle 1 stroke:#8e6aad,stroke-width:2px
    linkStyle 2 stroke:#e8a838,stroke-width:2px
    linkStyle 3 stroke:#4a90d9,stroke-width:2px
    linkStyle 4 stroke:#5a7a90,stroke-width:2px
    linkStyle 5 stroke:#34a870,stroke-width:2px
    linkStyle 6 stroke:#8e6aad,stroke-width:2px
```

### 10.4 Independent Security Audit Scope

The following areas MUST be covered by an independent security audit before production launch (Phase 5):

| Audit Area | What to Verify | Priority |
|------------|---------------|----------|
| ZK ballot circuit | Soundness, completeness, zero-knowledge property | P0 |
| Schulze tally algorithm | Correctness against reference implementations; no manipulation vectors | P0 |
| KYC badge issuance flow | No path to false attestation without compromising KYC partner | P0 |
| Namespace key management | Multisig + vault configuration; key rotation procedure | P0 |
| Voter Gas Faucet | Sybil-resistant disbursement; no double-grant; rate limiting | P1 |
| Chain wind-down procedure | No value leakage; SWEEP step correctness (if applicable per §8.7.2a) | P1 |
| WLC consensus implementation | Byzantine fault tolerance; no data divergence after partition heal | P1 |
| Cross-chain result rollup | Riding→tally aggregation integrity; no result substitution | P1 |
| Delegation graph traversal | Cycle detection; depth limits; no amplification attacks | P2 |
| Mobile election officer protocol | Chain of custody integrity; sealed ballot tamper evidence | P2 |

---

*This proto-design document defines the conceptual models, data structures, and interaction patterns for each major LiquidVote subsystem. For technology choices, sprint plans, deployment configurations, testing strategy, and build phasing, see [05-PROTO_IMPLEMENTATION.md](05-PROTO_IMPLEMENTATION.md). Each subsystem includes enough detail to begin prototyping while clearly marking decisions that require further research.*

---

## Version History

| Version | Date | Author | Summary of Changes |
|---------|------|--------|--------------------|
| 1.0 | 2026-03-16 | Myles Dear | Initial design: 9 subsystems (identity, delegation, deliberation, voting, learning, shadow parliament, database, node economics/funding, accessibility). Incorporates all-on-chain principle, LF table retirement, chain-sharing heuristics, three-tier voting, participation-scaled chains, GaaS-Government/Private pricing, 6-stream funding model with full cost-gap analysis, light-client architecture (§1.4), PII vault, encrypted backup, non-custodial staking pool, geometric delegation decay, ZK secret ballot, assisted voting protocol. |
| 1.1 | 2026-03-24 | Myles Dear | Added §8.7.2a currency deliberation (Options A/B/C with sources, Verus Discord questions). Added conditional SWEEP step (6a) in §4.4.4 wind-down. Added §10 Security Design: attack surface minimization principle, per-subsystem threat design, trust boundary diagram, independent audit scope. Cross-references to WHITEPAPER.md §15. |
