# Persistent Interactive World Framework (`v1.0-RFC` / `v14`)

A local-first, hardware-aware systems architecture for **infinite-horizon persistent RPGs and physics-driven sandboxes**—combining deterministic physics, an atomic SQLite WAL world state, SSD-offloaded canonical lore, elastic looped 4B NPCs, hierarchical JEPA spatial planning, biomechanical RL swordplay, and an asynchronous code-generating World Architect.

> **Why this exists:** Pure video world models hallucinate pixels frame-by-frame and lose object permanence after ~60 seconds. By anchoring ground truth in deterministic engine code (`Godot 4`, `Unreal 5`, `Bevy/Rust`, `Jolt Physics`) and separating real-time gameplay from asynchronous world building, a single 24–64 GB consumer workstation or laptop can run a cohesive, multi-hour interactive world locally.

---

## Core Architecture (4 Decoupled Layers)

1. **Layer 1 — Deterministic Physics & State Core (`60–120+ Hz`):**
   * **Rigid-Body & Elemental Physics:** Jolt/engine physics with fixed-timestep clamping (`max_substeps = 2`), camera-proximity Physics LOD, and a **GPU Sparse Voxel Hash Grid** (`<0.1 ms` line-of-sight and systemic chemistry propagation: fire, water, conductivity, structural stress).
   * **0-Latency State & Crash-Safe Journal:** An **In-Memory ECS Shadow State** serves instant reads while an **Exclusive I/O-Thread SQLite WAL Ring Buffer** (`__RELOAD_DB__`, `sqlite3.Connection.backup()`, `deque(maxlen=512)`) commits batched transactions asynchronously.
2. **Layer 2 — Neural Visual, Audio & Lip-Sync Presentation:**
   * **Stutter-Free Rendering:** Pre-warmed parameterized uber-shaders (eliminating Vulkan/DX12 PSO compilation hitches) paired with GPU-decoded **Neural Geometry Codecs** (`5x–10x` mesh bandwidth reduction).
   * **Expressive Speech & Foley:** Sub-100ms streaming emotional TTS locked to hardware audio sample clocks for zero-drift ARKit viseme lip-sync, regulated by a **Spatial Audio Turn-Taking Arbiter** (max 1 primary speaker + 1 distant bark) and collision-driven neural Foley.
3. **Layer 3 — Elastic Looped NPC Cognition & Biomechanical Combat:**
   * **Looped 4B NPC Brain (`Dory 2.0 4B` / `PLT` / `MoR`):** Dynamically scales recurrent depth from **1 loop** (casual chatter) to **4 loops** (quest logic, deception, tactical planning) inside `~2.7 GB` VRAM (`last_loop` KV cache + `44%` fewer output tokens via silent latent reasoning).
   * **Infinite Lore Without VRAM Bloat:** **Engram Conditional Memory** offloads `50–100+ GB` of static `O(1)` world lore and crafting tables onto system RAM or NVMe SSD (`mmap`, `<3%` overhead), paired with **Provenance-Tagged Memory Tiers (`Tier A / B / C`)** to prevent multi-hour hallucination drift.
   * **Three-Tier Martial Combat (`For Honor` / `Hellish Quart` Style):**
     1. *Tactical Mind (`5–10 Hz`):* Looped 4B LLM selects high-level combat intents.
     2. *Latent Spatial Planner (`20–30 Hz`):* **H-JEPA** rolls out footwork/cover trajectories in latent space, compressed via a **256-Token VQ-Codebook** (`1 token` into the LLM) with an **`0xFF_OOD` Out-of-Distribution Bypass** for novel/anomalous hazards.
     3. *Biomechanical Motor Policy (`60–120+ Hz`):* Spectral-norm orthogonalized (**Muon / Tensorion**) RL policy trained on HEMA/kenjutsu mocap, blended with target poses via tunable **PD-controller stiffness** and hit-stop frames.
4. **Layer 4 — Asynchronous World Architect & Compiler Gate:**
   * **Cold / Warm / Hot Generation Cadence:** Pre-bakes macro-geography and registries before New Game (**Cold**), advances off-screen wars/economies during campfire rests (**Warm**), and streams verified local dungeons/quests asynchronously (**Hot**).
   * **Hybrid Asset Factory & Pacing Director:** A **Souls/Zelda Pacing & Tension Curve Director** enforces topological level graphs (intensity valleys, shortcut loops, risk-reward sightlines) before sparse local Dev Models (`Qwen3-Coder-Next` 80B/3B-active or `Devstral Small 2` 24B) synthesize `bpy`/PCG architecture and weapons, while organic creatures route through local Image-to-3D + auto-rigging.
   * **Closed-Loop Compiler Gate:** Headless collision/navmesh checks (`32m HPA*` dirty-tile splicing), a `15M`-parameter **LeWorldModel (`SIGReg`)** latent physics-surprise critic, stat curve clamping, and automated **RL Player-Bot** difficulty balancing.

---

## Three-Tier Simulation Integrity Slider (`TABS`-Style Sandbox)

* **Tier 1 — Strict Canonical Mode (Default):** Zero-Trust Capability Tool Gateway validates every AI state proposal against deterministic SQLite invariants (`sim_tick` rollback horizon guards, inventory ownership, stat caps).
* **Tier 2 — Adaptive Rationalization ("Lore-Healing"):** Allows out-of-era spawns or setting contradictions while triggering an emergency **Lore Patch** (planar rifts, ancient awakenings) so guards and factions react coherently.
* **Tier 3 — Unbound Chaos Console (`~`):** Full `TABS`-style physics sandbox with unrestricted boss/unit spawning, alliance overrides, and automatic `SQLite + Zstd` delta-save branching—plus **Provenance-Filtered Cherry-Pick Promotion** to merge cool `Tier B` sandbox creations back into canonical saves.

---

## Hardware & Runtime Optimization Stack (`24–64 GB` Consumer Target)

* **Quantization & Kernels:** `GRINQH` channel-graded sub-4-bit quantization + `SinkRound` + Register-Recycled `NVFP4` / `SageAttention3` kernels (`1.64x` consumer RTX speedup).
* **Throughput Accelerators:** `EAGLE-3` / Loop-1 self-drafting + Zero-Compute Prompt Lookup Drafting (`PLD`) + `EXSPEC` length-grouped batching + `LoopCD` contrastive decoding + Domain Vocabulary Pruning.
* **KV Memory & IPC:** Static PagedAttention KV Arenas with `ECM` value-merged eviction + Hot-Reset micro-checkpoints (`<1.5 GB` KV for `20+` live NPCs) and Zero-Copy Shared-Memory Ring Buffers (`GGML_BACKEND_DL`).
* **Four Hard Runtime Governors:** VRAM Watermark Governor (`75%` cap / `3 GB` safety floor), Fixed-Timestep Clamping + Physics LOD, Exclusive I/O-Thread SQLite WAL Ring Buffer, Thermal Frame-Pacing Governor (`72+ FPS` floor), and Non-Blocking Watchdog Deadlines (`15 ms` combat / `250 ms` dialogue).

---

## Quickstart (`seed_harness.py`)

Requires **Python 3.10+** (standard library only—zero external dependencies):

```bash
python3 seed_harness.py
```

The harness demonstrates:
1. **0-Latency In-Memory ECS Reads** backed by an **Exclusive I/O-Thread SQLite WAL Journal**.
2. **Concurrent Double-Spend Race Protection** (two buyers attempting to claim the last `iron_longsword` on the same tick).
3. **Zero-Trust Canonical Blocking vs. TABS Chaos Mode** (forking a safe SQLite WAL snapshot via `conn.backup()`, spawning an out-of-era mech, triggering `0xFF_OOD` tactical bypasses, and cherry-picking a `TIER_B` boss back into canonical state).

---

## Repository Contents

* `README.md` — Architectural overview and quickstart guide.
* `seed_harness.py` — Zero-dependency `v1.0-RFC` Python reference runtime (`ECS Shadow State` + `SQLite WAL` + `Three-Tier Integrity Slider`).
* `Persistent_Interactive_World_Framework-v14.pdf` — Complete `v1.0-RFC` technical specification, hardware sizing, evolution log (`v1 -> v14`), and 29-point stress-test ledger.
* `CONTRIBUTING.md` — Architectural invariants and Milestone 1–4 roadmap (`Godot 4 / Bevy IPC`, `llama.cpp` benchmarks, `Blender + LeWorldModel` gate, `HEMA RL` motor policies).
* `LICENSE` — Apache License 2.0.

---

*Co-architected with Gemini as an open-source reference blueprint (`Apache-2.0`).*
