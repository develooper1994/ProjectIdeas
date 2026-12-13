# COL-001 — Data collection architecture diagrams

[← Önceki](30-P1-collection-handoff.md) · [Tasarım rehberi](../TASARIM.md) · [Sonraki →](28-P1-collection-orchestration.md)

Date: 2026-12-12. Visual companion to [COL-001](28-P1-collection-orchestration.md), exact parent blob `584df4e498cf986a0c2dea6590aa2e2cc1b98298`. These Mermaid diagrams illustrate the existing design; they do not introduce new state enums, wire schemas, runtime services, permissions or implementation gates. The existing specifications remain authoritative.

## 1. Component architecture and ownership

```mermaid
flowchart TB
    Client["Authorized caller / Edge"]
    subgraph SO["SourceOps"]
      Catalog["Candidate catalog<br/>Tags, cost, auth, access profiles"]
      Registry["Active source / dataset registry"]
      Coord["Acquisition coordinator"]
      Bridge["Collector bridge<br/>Manifest + CollectorRecord"]
      Catalog -->|"Discovery hints only"| Coord
      Registry -->|"Exact version and profile"| Coord
      Coord -.->|"Bind approved profile"| Bridge
    end
    subgraph ACQ["Independent acquisition"]
      Connector["Fetch-only connector"]
      Provider["Upstream provider"]
      Connector <-->|"Approved request / native response"| Provider
    end
    subgraph EC["EconData Core"]
      Intake["Canonical intake and quality"]
      Storage["Typed storage ports"]
      Evidence["Receipt, coverage and evidence query"]
      Intake -->|"Validated publication command"| Storage
      Storage --> Evidence
    end
    Policy["Risk & Policy<br/>Rights, grant, budget, fence"]
    Runtime["Generic runtime / scheduler<br/>Later conditional integration"]
    Client --> Coord
    Runtime -.->|"Authorized trigger"| Coord
    Coord --> Connector
    Connector -->|"Untrusted native output"| Bridge
    Bridge --> Intake
    Evidence -->|"Receipt and gaps"| Coord
    Evidence -->|"Authorized query"| Client
    Policy -.-> Coord
    Policy -.-> Connector
    Policy -.-> Intake
    Policy -.-> Evidence
```

Logical interactions, not compile-time dependencies. The connector may also be invoked independently with authorized credentials, without registry, database or InvestmentOS. The coordinator directs acquisition; EconData owns semantic publication; storage owns durable transaction mechanics.

## 2. Candidate discovery and source activation

```mermaid
flowchart TD
    A["Discover source and dataset candidate"] --> B["Match tags and access predicates<br/>on the same profile"]
    B --> C["Review exact dataset, terms, origin,<br/>adapter, limits and credential lifecycle"]
    C --> D{"All required rights and<br/>profile evidence approved?"}
    D -->|No| E["Candidate only / gap<br/>No live acquisition"]
    D -->|Yes| F["Register immutable descriptor and binding"]
    F --> G["Authorized activation command<br/>Current generation, rights and review"]
    G --> H{"Active projection and current<br/>operation authority match?"}
    H -->|No| E
    H -->|Yes| I["Eligible for bounded request planning"]
    I -->|"Authority or health change"| J{"Rights revoked, profile invalid<br/>or source contained?"}
    J -->|Yes| K["Suspend or contain<br/>Recheck current output rights"]
    J -->|No| I
    K --> C
```

Catalog status, price tags, authentication hints and successful parsing cannot activate a source. FRED/ALFRED remains restricted under SRC-001. Runtime selection also requires current purpose, scope, budget and policy compatibility.

## 3. Managed request sequence

```mermaid
sequenceDiagram
    autonumber
    participant C as Caller
    participant O as SourceOps
    participant P as Risk & Policy
    participant F as Fetch-only connector
    participant U as Provider
    participant E as EconData Core
    participant S as Storage
    C->>O: Typed data request
    O->>P: Resolve authority and eligible binding
    P-->>O: Decision and current constraints
    alt Denied or no eligible binding
      O-->>C: Typed denial or gap (no fetch)
    else Eligible
      O->>E: Reconcile exact request identity
      alt Terminal receipt exists
        E->>P: Check current output authority
        E-->>O: Original receipt if authorized and intact
        O-->>C: Replay or typed denial
      else Commit uncertain
        E-->>O: Reconciliation required
        O-->>C: Unavailable until reconciled
      else New authorized request
        O->>P: Reserve and claim bounded attempt
        P-->>O: Reservation decision
        alt Reservation or claim denied
          O-->>C: Typed denial or defer (no fetch)
        else Claim granted
        O->>F: Approved request and capability
        F->>U: Authorized bounded I/O
        U-->>F: Native response
        F-->>O: Untrusted lossless output
        O->>E: Versioned collector interchange
        E->>P: Recheck rights, epoch and fence
        P-->>E: Current authority decision
        alt Denied or semantic validation fails
          E-->>O: Typed failure or permitted quarantine
        else Valid publication
          E->>S: Atomic authorized publication command
          S-->>E: Durable receipt or uncertain outcome
          E-->>O: Receipt or typed failure
        end
        O->>P: Settle trusted usage and check output rights
        O-->>C: Authorized result or explicit gap
        end
      end
    end
```

Illustrates successful transport inside the new-request branch; all failure branches follow the next diagram and existing fault/authority contracts. Synthetic/local imports have no provider network step. Each actual retry requires current budget and authority. The publication command revalidates the entire authority boundary; a prior check is insufficient.

## 4. Error containment, retry and recovery

```mermaid
flowchart TD
    A["Authorized scoped request"] --> B{"Existing terminal receipt?"}
    B -->|Yes| C["Check current rights and integrity<br/>Replay or deny"]
    B -->|No| D{"Commit outcome uncertain?"}
    D -->|Yes| E["Reconcile exact request<br/>Never blindly re-fetch"]
    D -->|No| F["Reserve budget and claim attempt"]
    F --> Q0{"Claim and reservation granted?"}
    Q0 -->|No| I
    Q0 -->|Yes| G{"Fetch outcome"}
    G -->|Transient| H{"Retry allowed within<br/>deadline and shared budget?"}
    H -->|Yes| F
    H -->|No| I["Explicit defer / gap"]
    G -->|"Auth or rights failure"| J["Stop affected binding"]
    G -->|"Drift or integrity failure"| K["Contain; quarantine only if permitted"]
    G -->|Response| L{"Current authority, fence<br/>and semantic checks pass?"}
    L -->|"Rights revoked"| J
    L -->|"Stale fence or cancellation"| I
    L -->|"Semantic or integrity failure"| K
    L -->|Yes| M["Atomic publication"]
    M --> N{"Durable commit confirmed?"}
    N -->|Yes| O["Receipt + coverage + outbox<br/>Acknowledge after commit"]
    N -->|No| E
    K --> T{"Eligible repairable defect?"}
    T -->|No| I
    T -->|Yes| P["Bounded repair candidate<br/>Golden fixtures and shadow"]
    P --> Q{"Independent review and<br/>current rights pass?"}
    Q -->|Yes| R["CAS promotion / lawful rollback"]
    Q -->|No| I
```

The repair branch applies to eligible repairable defects, not to a rights denial or every integrity incident. Storage faults follow specifications 24 and 26. Cancellation, stale leases and revoked rights prevent new side effects; an already durable commit is not undone.

## 5. Completeness and checkpoint semantics

```mermaid
flowchart LR
    A["Verified complete [0,2)"] --> B["Missing [2,4)"]
    B --> C["Verified complete [4,8)"]
    W["Contiguous watermark = 2"] -.-> B
    R["Authorized repair proves [2,4)"] --> T["Commit proof, receipt and outbox"]
    T --> V["Connected coverage [0,8)"]
    V --> Z["Contiguous watermark = 8"]
```

Transport cursors track eligible staged pages. Completeness watermarks track positively proven contiguous economic coverage. Catalog generations track immutable publication. They are independent. An HTTP 200, a maximum observed date, an unverified empty response or a partial interval is never a completeness proof. A coverage proof is committed atomically with its publication receipt and outbox.

## 6. Automation and scheduling boundary

```mermaid
flowchart TD
    A["Explicit authorized need<br/>P1 request-driven"] --> O["SourceOps due-window and hole planning"]
    B["Approved release/calendar trigger<br/>Conditional later integration"] -.-> R["Generic Agent Runtime scheduler"]
    C["Approved periodic trigger<br/>Conditional later integration"] -.-> R
    R -.-> O
    M["Approved metadata refresh trigger"] -.-> R
    R -.-> X["SourceOps metadata review proposal<br/>No activation or data ingestion"]
    O --> D{"Eligible binding and<br/>bounded capacity?"}
    D -->|No| E["Defer / gap / candidate discovery"]
    D -->|Yes| F["Bounded acquisition request"]
    F --> G["Fetch-only connector"]
    G --> H["EconData publication / receipt"]
    H -.->|"Feedback for a later authorized request"| O
```

Receipt feedback informs later plans; it does not itself create an endless loop or authorize new network work. No mandatory polling of all catalog sources, per-connector scheduler or separate queue database. The optional generic scheduling path remains subject to the existing release gates.

## 7. Connector repair and rollback

```mermaid
flowchart TD
    A["Detect drift"] --> B["Contain affected binding"]
    B --> C["Propose isolated versioned candidate"]
    C --> D["Golden fixture and differential tests"]
    D --> E{"Tests pass?"}
    E -->|No| F["Reject candidate / bounded failure count"]
    F -->|"Fewer than 3 failed candidates"| C
    F -->|"3 failed candidates"| X["Escalate / keep disabled"]
    E -->|Yes| G["Authorized shadow comparisons"]
    G --> H{"Required shadow protocol and<br/>independent review satisfied?"}
    H -->|No| I["Remain shadow or reject"]
    H -->|Yes| J{"Current rights, epoch and CAS match?"}
    J -->|No| X
    J -->|Yes| K["Promote approved version"]
    K --> L{"Regression detected?"}
    L -->|Yes| M["Rollback lawful champion or disable"]
    L -->|No| N["Monitor"]
```

The default shadow threshold is at least 20 successful authorized comparisons and at least 72 hours, unless a reviewed source-specific protocol was approved before candidate execution. No candidate may alter its own test expectations, authorization, source identity or quality gates.

## Review status

These seven editable Markdown diagrams are documentation projections of COL-001, specifications 13/15/22/24/25/26/27 and SRC-004. No new behavior or independent approval claimed. The parent specification, pinned briefs, schema and card register remain unchanged. Author corrected reservation/authority failure, repair eligibility, coverage transaction and metadata/receipt feedback paths during the follow-up review. Actual render verification completed: 7/7 Mermaid blocks rendered as valid SVG (XML and viewBox checked), with exact source SHA-256 matches. See [verification evidence](../research/16-native-and-diagram-verification.md). This is author-side renderability evidence, not human SVG layout inspection or independent architectural approval.
