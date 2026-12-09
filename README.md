<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/hero-dark.25652dd400.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/hero-light.341d88ccc8.svg" />
    <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/hero-light.341d88ccc8.svg" width="100%" alt="penguy. — Principal Systems & Product Engineer" />
  </picture>
</p>

<p align="center">
  <a href="mailto:duycaduoc0704@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-email-dark.77d9709b5e.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-email-light.c6927065ed.svg" /><img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-email-light.c6927065ed.svg" height="36" alt="Email duycaduoc0704@gmail.com" /></picture></a>&nbsp;&nbsp;<a href="https://github.com/kdy74"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-github-dark.519db1be4b.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-github-light.428e7903a8.svg" /><img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-github-light.428e7903a8.svg" height="36" alt="GitHub @kdy74" /></picture></a>&nbsp;&nbsp;<a href="https://github.com/kdy74?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-repos-dark.6962d734c3.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-repos-light.798ff17019.svg" /><img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-repos-light.798ff17019.svg" height="36" alt="Explore Repositories" /></picture></a>
</p>

<br/>

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- 01 · CORE CAPABILITIES                                                  -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-1-dark.6580b4a27d.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-1-light.80b71ab66b.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-1-light.80b71ab66b.svg" width="100%" alt="01 Core Capabilities" />
</picture>

I'm **penguy.** (`@kdy74`) — a full-spectrum systems and product engineer operating out of Hanoi, Vietnam. Most software loses both speed and coherence at the handoff boundaries between **architecture, applied AI, interface craft, and infrastructure**. I eliminate those boundaries by owning the entire vertical slice: designing the domain model, building the distributed runtime, orchestrating the intelligence layer, and shipping tactile client software across web, native desktop, and mobile.

> **Current focus:** Architecting AI-native enterprise workspaces, local-first CRDT replication kernels in Rust, GPU-accelerated creative tooling, and zero-trust multi-tenant platforms that hold up under real production load.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/capabilities-dark.8802303600.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/capabilities-light.2ffe42af7f.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/capabilities-light.2ffe42af7f.svg" width="100%" alt="Core Capabilities: Distributed Systems, Applied AI, Product & Design Engineering, Security & Delivery" />
</picture>

<br/>

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- 02 · SYSTEM ARCHITECTURE                                                -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-2-dark.7e56baf9f6.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-2-light.31f45a4657.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-2-light.31f45a4657.svg" width="100%" alt="02 System Architecture" />
</picture>

Every ambitious product eventually becomes a distributed systems problem. Below is the reference topology I reach for when designing zero-trust, realtime, AI-native software — unifying low-latency client surfaces, policy enforcement, autonomous agent execution, and end-to-end observability into one cohesive pipeline.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/architecture-dark.6ff6a335ea.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/architecture-light.637586e0df.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/architecture-light.637586e0df.svg" width="100%" alt="System Architecture Topology Diagram" />
</picture>

<details>
<summary><b>View Production Engineering Standards &amp; Non-Negotiable Checklist</b></summary>

<br/>

| Layer | Engineering Standard | Verification Mechanism |
| :--- | :--- | :--- |
| **API & Contracts** | Strictly typed OpenAPI / Protobuf schemas, idempotency keys on all mutations, cursor pagination | Schema diff gates & contract tests in CI |
| **Data & Consistency** | Expand-contract zero-downtime migrations, row-level tenant isolation, outbox pattern for events | Automated migration dry-runs & query plan audits |
| **AI & Agents** | Sandboxed tool execution, structured output schemas, deterministic rubric evals & token budgets | Automated regression suite blocking merges |
| **Client Performance** | `< 16ms` frame budgets, optimistic local-first mutations, keyboard-first navigation & a11y parity | Core Web Vitals, trace profiling & visual diffs |
| **Security & Trust** | OIDC / Passkeys, Zanzibar-style ReBAC permissions, tamper-evident hash-chained audit ledgers | Policy unit tests, secret scanning & SAST |
| **Observability** | Structured JSON logs, OpenTelemetry trace propagation across async queues, SLO burn alerts | Synthetic canaries & live trace assertions |

</details>

<br/>

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- 03 · SELECTED SYSTEMS                                                   -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-3-dark.441ba3d1de.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-3-light.3a55e30c67.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-3-light.3a55e30c67.svg" width="100%" alt="03 Selected Systems" />
</picture>

A cross-section of platforms, engines, and products architected end-to-end — spanning enterprise AI workspaces, Rust synchronization kernels, GPU desktop tooling, zero-trust infrastructure, mobile craft, and evaluation pipelines.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/projects-dark.8cadab8abe.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/projects-light.80a3fba57d.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/projects-light.80a3fba57d.svg" width="100%" alt="Selected Systems: Aether OS, VortexDB, Kinetix Studio, Sentinel Mesh, Pulse, Prism Eval" />
</picture>

<details>
<summary><b>Read Full Architectural Dossiers — 6 System Deep Dives</b></summary>

<br/>

#### `SYS-01` — Aether OS · *AI-Native Enterprise Workspace & Agent Runtime*
- **Scope:** Designed a multi-tenant collaborative platform uniting document workflows, structured multi-branch approval state machines, and autonomous tool-calling agents under strict enterprise governance.
- **Key Engineering:** Built a DAG-based agent orchestrator with deterministic human-in-the-loop checkpoints, hybrid dense + BM25 retrieval over `pgvector`, and cryptographic hash-chained audit logs covering every human and AI action.
- **Stack:** `Next.js` · `TypeScript` · `NestJS` · `Rust` · `PostgreSQL` · `pgvector` · `Redis` · `MCP`

#### `SYS-02` — VortexDB · *Local-First CRDT Sync & Edge Replication Engine*
- **Scope:** Engineered a high-throughput synchronization runtime enabling web, desktop, and mobile clients to operate at zero latency offline and converge seamlessly across distributed regions.
- **Key Engineering:** Authored the core state-based delta CRDT engine in Rust compiled to both native binaries and WebAssembly, paired with compressed binary frame multiplexing over WebSockets and sub-15ms p99 edge fan-out.
- **Stack:** `Rust` · `WebAssembly` · `SQLite` · `PostgreSQL` · `WebSockets` · `Protobuf`

#### `SYS-03` — Kinetix Studio · *GPU-Accelerated Motion & Interface Prototyping IDE*
- **Scope:** Built a lightweight native desktop environment for designing physics-driven interfaces, shader materials, and stateful component transitions with direct production code export.
- **Key Engineering:** Combined a Tauri v2 / Rust shell with a custom WebGPU (`WGSL`) scene renderer hitting locked 120fps on high-DPI displays, alongside an AST code generator outputting clean React, SwiftUI, and Flutter primitives.
- **Stack:** `Tauri v2` · `Rust` · `WebGPU` · `WGSL` · `TypeScript` · `React`

#### `SYS-04` — Sentinel Mesh · *Zero-Trust Policy Gateway & Observability Plane*
- **Scope:** Architected a programmable edge gateway enforcing identity, fine-grained relationship authorization, and compliance telemetry across polyglot microservice fleets.
- **Key Engineering:** Implemented a sub-millisecond Zanzibar-inspired ReBAC evaluator in Go with in-memory graph caching, OIDC/WebAuthn passkey federation, adaptive rate limiting, and native OpenTelemetry trace correlation.
- **Stack:** `Go` · `eBPF` · `OIDC / Passkeys` · `OpenTelemetry` · `Kubernetes` · `Terraform`

#### `SYS-05` — Pulse · *Cross-Platform Athletic Telemetry & Adaptive Coaching App*
- **Scope:** Crafted an offline-first iOS and Android performance companion translating biometric signals, training volume, and recovery patterns into adaptive daily programming.
- **Key Engineering:** Engineered tactile spring-driven gesture choreography, live haptic rest timers, HealthKit / Health Connect bidirectional sync, and an on-device CoreML / quantized inference engine for instant fatigue modeling.
- **Stack:** `Flutter` · `SwiftUI` · `Dart` · `CoreML` · `SQLite` · `HealthKit`

#### `SYS-06` — Prism Eval · *Deterministic LLM Evaluation & Regression Platform*
- **Scope:** Built a continuous quality harness treating prompts, retrieval pipelines, and multi-step agent trajectories with the same rigor as traditional unit and integration tests.
- **Key Engineering:** Designed versioned golden datasets, multi-judge rubric grading, latency/cost ceiling assertions, and automated GitHub Actions PR summaries backed by ClickHouse analytics for longitudinal trend inspection.
- **Stack:** `Python` · `FastAPI` · `ClickHouse` · `MCP` · `GitHub Actions` · `Docker`

</details>

<br/>

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- 04 · TECHNICAL MATRIX                                                   -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-4-dark.a5f4e66658.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-4-light.7c58d26976.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-4-light.7c58d26976.svg" width="100%" alt="04 Technical Matrix" />
</picture>

Tools are chosen for the constraints of the problem, never for tribal allegiance — Rust when predictability and memory ceilings matter, TypeScript and SwiftUI when velocity and interaction craft lead, Go for clean concurrency, and Python for ML orchestration.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/stack-dark.6df2e94912.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/stack-light.5b4526c726.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/stack-light.5b4526c726.svg" width="100%" alt="Technical Matrix across 7 architectural layers" />
</picture>

<br/>

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- 05 · ENGINEERING PRINCIPLES                                             -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-5-dark.e7542aaa19.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-5-light.f2007ff47f.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-5-light.f2007ff47f.svg" width="100%" alt="05 Engineering Principles" />
</picture>

Codebases decay when standards are implicit. These are the non-negotiables I architect around from the very first commit.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/principles-dark.d5c526156a.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/principles-light.b4662e9095.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/principles-light.b4662e9095.svg" width="100%" alt="Six Engineering Principles" />
</picture>

<p align="center">
  <code>DISCOVER</code> &nbsp;→&nbsp; <code>ARCHITECT</code> &nbsp;→&nbsp; <code>PROTOTYPE</code> &nbsp;→&nbsp; <code>BENCHMARK</code> &nbsp;→&nbsp; <code>SHIP</code> &nbsp;→&nbsp; <code>INSTRUMENT</code>
</p>

<br/>

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- 06 · SIGNAL & CONTACT                                                   -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-6-dark.e84d4b622c.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-6-light.da3636106b.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/section-6-light.da3636106b.svg" width="100%" alt="06 Signal & Contact" />
</picture>

Always glad to connect on **zero-to-one product architecture, AI-native systems, high-craft interface engineering, or technically ambitious collaborations**. Reach out directly — thoughtful messages always get a thoughtful reply.

<p align="center">
  <a href="mailto:duycaduoc0704@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-email-dark.77d9709b5e.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-email-light.c6927065ed.svg" /><img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-email-light.c6927065ed.svg" height="36" alt="Email duycaduoc0704@gmail.com" /></picture></a>&nbsp;&nbsp;<a href="https://github.com/kdy74"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-github-dark.519db1be4b.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-github-light.428e7903a8.svg" /><img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-github-light.428e7903a8.svg" height="36" alt="GitHub @kdy74" /></picture></a>&nbsp;&nbsp;<a href="https://github.com/kdy74?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-repos-dark.6962d734c3.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-repos-light.798ff17019.svg" /><img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/cta-repos-light.798ff17019.svg" height="36" alt="Explore Repositories" /></picture></a>
</p>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/footer-dark.2a0a4c16a0.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/footer-light.85ef871c30.svg" />
  <img src="https://raw.githubusercontent.com/kdy74/kdy74/main/assets/generated/footer-light.85ef871c30.svg" width="100%" alt="penguy. — Make the complex feel inevitable." />
</picture>
