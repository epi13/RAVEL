# Gen-10 Native MNCS RAVEL Bootstrap & Qualification

RAVEL is implemented in pure MNCS (`src/ravel/*.mncs`, `tests/native/*.mncs`, and the 15 existing `mncs/workspace/ravel/*.mncs` modules) with zero maintained host-language implementation files. All frozen historical research evidence, evaluation JSON records, schemas, and documentation under `ravel_versions/`, `docs/`, `schemas/`, `studies/`, `research/`, and `evidence/` remain preserved untouched.

## Native Modules & Ecosystem Integration

- `src/ravel/adaptation.mncs` (`mncs.ravel.adaptation.v1`) — evidence-grounded adaptive core implementing the learning progression (`Context -> Hypothesis -> BoundedIntervention -> ForgeEvidence -> GovernedDisposition -> CausalAttribution -> ProvisionalPrinciple -> TransferVerification -> ReusableStrategy`), strict evaluator independence (blocking candidate deviation overrides and `UNKNOWN -> PASS` confidence promotion), strictly monotone negative-knowledge retention (`counterexample_count` never decremented by later successes), Harness regression invalidation, resource-budget refusal, and checkpoint interruption recovery rejecting uncommitted partial entries.
- `src/ravel/orchestrator.mncs` (`mncs.ravel.orchestrator.v1`) — composes RAVEL with the Gen-10 converted ecosystem across **9 repositories** (`mncs-atlas`, `mncs-doctor`, `mncs-debug`, `mncs-vm`, `mncs-environment`, `mncs-fabric`, `mncs-platform`, `mncs-stdlib`, `RAVEL`), plus native CLI command parsing (`select`, `intervene`, `evaluate`, `learn`, `transfer`, `checkpoint`, `recover`, `pressures`, `status`) and standalone `ravel_adaptive_cycle` entry point.
- `tests/native/adaptation_learning_tests.mncs` & `tests/native/orchestrator_ecosystem_tests.mncs` — native verification suites covering all 8 integrated Gen-10 scenarios (**2/2 suites PASS**).
- `mncs/workspace/ravel/*.mncs` — all 15 existing native RAVEL modules preserved (`budget`, `checkpoint`, `core`, `evidence`, `forge`, `identity`, `lifecycle`, `loop`, `memory`, `obligation_planning`, `planning`, `provider`, `task`, `types`, `verification_policy`).

## Standalone Bootstrap & Local Measurements

- **Full 9-repository VM artifact** (`mncs.ravel.orchestrator.v1::ravel_adaptive_cycle`): `sha256:e9e5768f375efcd439d8a2fd66f6b4456d46bea84b24e87e9428b8a48271145f` (13.498 s MNCS → VM artifact).
- **Transitional standalone ELF** (Gen-10 → transitional C11 → `gcc -O2 -lm`, 53.095 s):
  - Footprint: **717,384 bytes** (~700.6 KiB)
  - Peak RSS: **4,524 KiB** (~4.4 MiB)
  - Zero-toolchain throughput (`env -i PATH=/nonexistent`, 50-run average): **1.55 ms/call** (**644.8 calls/s**)
  - Cross-surface transition digest: `2526640510994631183`
  - Agent tool calls saved per repeated-pressure cycle: **4** (reusing Atlas pressure deduplication + Doctor verified correction instead of rediscovering and re-diagnosing)
- **Compact constrained-worker artifact** (`mncs.ravel.adaptation.v1::evaluate_intervention`): `sha256:0e17ffaac5790586c087d26fe426c58b308b105856bb487e36aed0f5b2d5c7d9` (15,043 bytes generated C11).

## Live Heterogeneous Qualification (4 Surfaces)

All remote workers executed the native binary phase under `PATH=/nonexistent` via the enrolled Fabric controller (`mncs-fabric` `0.2.0a31`):

| Surface | Worker ID | Artifact | Outcome | Receipt Identity | Notes |
| --- | --- | --- | --- | --- | --- |
| Fedora Linux (x86_64/glibc) | local | Full 9-repo ELF (`717,384 B`) | **PASS** | local verified | `1.55 ms/call`, `4,524 KiB` RSS |
| Alpine Linux (x86_64/musl) | `collamore02-alpine` | Full 9-repo ELF | **PASS** | `52b431c7817da17c36b4fe64a449f7995800158dc341b19e72f9e753dd74af7e` | `exit_code=0`, `57,955.9 ms` e2e, `104 B` stdout |
| FreeBSD (amd64) | `worker-04` | Full 9-repo ELF | **PASS** | `6dd2417b5104a895ed2e7a1ec1ba02a2c2760249220291250b297f19bcd51ee9` | `exit_code=0`, `42,062.3 ms` e2e, `103 B` stdout |
| Raspberry Pi Zero 2 W (ARM64) | `raspberry-pi` | Compact artifact (`15.0 KB` C11) | **PASS** | `dc30727c9752f007e06ddb13e4ce9abb8026f35583648893db8173f52b5535d2` | `exit_code=0`, `6,410.8 ms` e2e, `116 B` stdout |

## Genuine External Blockers (Tracked Explicitly)

1. **Durable On-Disk Checkpoint/Memory Persistence & Resident Service**: Durable disk persistence of RAVEL experience/checkpoints and resident service operation remain gated on native durable file I/O, atomic replace, and TCP/TLS/Unix-socket capability bindings in `mncs-language` / `mncs-compiler` / `mncs-platform`.
2. **Transitional Standalone ELF Construction**: Standalone native ELF construction remains transitional via C11 emission + GCC/Clang pending direct native machine-code emission in `mncs-compiler`.
3. **Live Fabric Controller Transport**: Remote dispatch still transits the running Python Fabric controller daemon (`0.2.0a31`).
