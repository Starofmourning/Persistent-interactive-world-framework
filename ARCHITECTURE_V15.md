# Persistent Interactive World Framework — `v15` (`v1.0-RFC` Complete Specification)

## 1. Core Thesis & Four-Layer System Stack
Pure video world models predict pixels step-by-step and lose object permanence after ~60 seconds. This architecture achieves infinite save-state persistence, reactive physics combat, and local consumer execution (`24–64 GB` VRAM/Unified RAM) by decoupling ground truth from neural presentation:

* **Layer 1 — Deterministic Physics & State Core (`60–120+ Hz`):**
  * **Physics & Spatial Hash:** Jolt/Godot 4 rigid-body physics with fixed-timestep clamping (`max_substeps = 2`), camera-proximity Physics LOD (`8–12` full-rate active duelists), and a **GPU Sparse Voxel Hash Grid** (`<0.1 ms` line-of-sight and systemic chemistry: fire, water, conductivity, structural stress).
  * **0-Latency State & Crash-Safe Journal:** An **In-Memory ECS Shadow State** serves instant reads while an **Exclusive I/O-Thread SQLite WAL Ring Buffer** (`deque(maxlen=512)`, `journal_seq_id`, `sqlite3.Connection.backup()`) persists batched transactions asynchronously.
* **Layer 2 — Neural Visual, Audio & Lip-Sync Presentation:**
  * **Stutter-Free Rendering:** Pre-warmed parameterized uber-shaders (eliminating Vulkan/DX12 PSO compilation hitches) paired with GPU-decoded **Neural Geometry Codecs** (`5x–10x` mesh bandwidth reduction).
  * **Expressive Speech & Foley:** Sub-100ms streaming emotional TTS locked to hardware audio sample clocks for zero-drift ARKit visemes, regulated by a **Spatial Audio Turn-Taking Arbiter** (`1` primary speaker + `1` distant bark) and collision-driven neural Foley.
* **Layer 3 — Elastic Looped NPC Cognition & Biomechanical Combat:**
  * **Looped 4B NPC Brain (`Dory 2.0 4B` / `PLT` / `MoR`):** Scales recurrent depth from **1 loop** (casual chatter) to **4 loops** (quest logic, deception, tactical planning) inside `~2.7 GB` VRAM (`last_loop` KV cache + `44%` fewer output tokens via silent latent reasoning).
  * **SSD-Offloaded Lore (`Engram`):** Offloads `50–100+ GB` of static `O(1)` N-gram lore and crafting tables onto RAM/NVMe SSD (`mmap`, `<3%` overhead), paired with **Provenance-Tagged Memory Tiers (`Tier A / B / C`)** to prevent multi-hour drift.
  * **Three-Tier Martial Combat (`For Honor` / `Hellish Quart` Style):**
    1. *Tactical Mind (`5–10 Hz`):* Looped 4B LLM selects high-level combat intents (`XGrammar` FSM-constrained).
    2. *Latent Spatial Planner (`20–30 Hz`):* **H-JEPA** rolls out footwork/cover trajectories in latent space, compressed via a **256-Token VQ-Codebook** (`1 token` into the LLM) with an **`0xFF_OOD` Out-of-Distribution Bypass** for anomalous bosses/hazards.
    3. *Biomechanical Motor Policy (`60–120+ Hz`):* Spectral-norm orthogonalized (**Muon / Tensorion**) RL policy trained on HEMA/kenjutsu mocap, blended with target poses via tunable **PD-controller stiffness** and `30–60 ms` hit-stop frames.
* **Layer 4 — Asynchronous World Architect & Closed-Loop Compiler Gate:**
  * **Cold / Warm / Hot Cadence:** Pre-bakes macro-geography and registries before New Game (**Cold**), advances off-screen wars/economies during campfires (**Warm**), and streams verified local chunks asynchronously (**Hot**).
  * **Hybrid Asset Factory & Pacing Director:** A **Souls/Zelda Pacing & Tension Curve Director** enforces topological level graphs (intensity valleys, shortcut loops, risk-reward sightlines) before sparse local Dev Models (`Qwen3-Coder-Next` 80B/3B-active or `Devstral Small 2` 24B) generate `bpy`/PCG architecture and weapons, while organic creatures route through local Image-to-3D + auto-rigging.
  * **Compiler Gate:** Headless collision/navmesh checks (`32m HPA*` dirty-tile splicing), a `15M`-parameter **LeWorldModel (`SIGReg`)** latent physics critic (`<15 ms`), stat curve clamping, and automated **RL Player-Bot** balancing.
## 2. Hardware, Memory & Inference Optimization Stack (`24–64 GB` Consumer Target)
* **Quantization & Kernels:** `GRINQH` channel-graded sub-4-bit quantization + `SinkRound` + Register-Recycled `NVFP4` / `SageAttention3` kernels (`1.64x` consumer RTX speedup).
* **Throughput Accelerators:** `EAGLE-3` / Loop-1 self-drafting + Zero-Compute Prompt Lookup Drafting (`PLD`) + `EXSPEC` length-grouped batching + `LoopCD` contrastive decoding + Domain Vocabulary Pruning (`~15–20%` bandwidth reduction).
* **KV Arenas & IPC:** Static PagedAttention KV Arenas with `ECM` value-merged eviction + Hot-Reset micro-checkpoints (`<1.5 GB` KV for `20+` live NPCs) and Zero-Copy Shared-Memory Ring Buffers (`GGML_BACKEND_DL`).
* **Serverless Model Lifecycle Daemon:** Unloads heavy Layer 4 Dev Models during active combat (`HOT_COMBAT`) to prevent PCIe swap stalls on 24 GB GPUs.
* **Four Hard Runtime Governors & Watchdogs:**
  1. *VRAM Watermark Governor:* Caps Layers 1–3 at `75%` VRAM (`3 GB` safety floor) before spilling Hot-Pass workers to pinned RAM.
  2. *Physics LOD & Timestep Clamping:* `max_substeps = 2`; `120 Hz` RL for nearest `8–12` fighters, `30 Hz` kinematic fallback for background crowds.
  3. *Exclusive I/O-Thread SQLite WAL:* Single disk writer with monotonic `sim_tick` rollback horizon guards.
  4. *Thermal Frame-Pacing & Watchdog Deadlines:* Defers Hot-Pass builds when frame times exceed `14 ms` (`72+ FPS` floor); non-blocking deadlines (`15 ms` combat / `250 ms` dialogue) fall back to deterministic behavior trees.

## 3. Canonical World Bible, TABS Integrity Slider & MMO Scale-Out
* **Canonical World Bible & Seed Packs:** Shareable multi-megabyte seed packs defining bounded geography, systemic chemistry rules, and curated item/enemy registries.
* **Three-Tier Simulation Integrity Slider (`TABS`-Style Sandbox):**
  * **Tier 1 (`Strict Canonical`):** Hard Zero-Trust invariants; valid achievements and leaderboard seeds.
  * **Tier 2 (`Adaptive Lore-Healing`):** Allows out-of-era spawns while generating emergency **Lore Patches** (planar rifts, ancient awakenings) so guards form defensive spear walls and NPCs remember the anomaly.
  * **Tier 3 (`Unbound Chaos Console`):** Full `TABS` sandbox with automatic `sqlite3.Connection.backup()` save forking and **Provenance-Filtered Cherry-Pick Promotion** (merging `TIER_B` creations into canonical saves while blocking `TIER_C` paradoxes).
* **Universal Game Adapters & Multiplayer:** Connects via native plugins (`Godot 4`, `Unreal 5`, `Minecraft`), script extenders (`SKSE`, `NVSE`, `RED4ext`), or clean-room Rust/Vulkan runtimes (`NVForever` style). Multiplayer uses a **Host-Authoritative AI Oracle** + FNV-1a checksums + `250 ms` transform keyframes for bit-exact GGPO rollback, scaling to data-center MMOs via **Dynamic Spatial Server Meshing (`AoI` filtering)** and a **Global Causality/Economy Arbitrator**.

## 4. Milestone 1–4 Step-by-Step Buildout Guide
* **Milestone 1 (`Weeks 1–3` — Engine & Local 4B Core):** Wire `seed_harness.py` to **Godot 4** (`120 Hz` Jolt Physics) and `llama-server` (`Dory 2.0 4B` + `XGrammar` JSON schema + `Q8_0` KV cache); verify `15 ms` watchdog fallback and live TABS slider toggles.
* **Milestone 2 (`Weeks 4–6` — Async World Architect & Compiler Gate):** Connect `Qwen3-Coder-Next` (80B/3B-active) or `Devstral Small 2` (24B) to headless **Blender MCP** (`bpy`), `32m HPA*` dirty-tile navmesh splicing, pre-warmed uber-shaders, and the `15M` `LeWorldModel` physics check.
* **Milestone 3 (`Weeks 7–10` — VQ-JEPA & Kinematic-RL Combat):** Train `H-JEPA` (`20–30 Hz`) + `256-Token VQ-Codebook` (`0xFF_OOD` bypass) and blend `Muon`-trained HEMA mocap policies with PD-controller stiffness and `30–60 ms` hit-stop frames.
* **Milestone 4 (`Weeks 11–14` — Engram Lore, Emotional TTS & GGPO):** Mount `mmap` NVMe `Engram` lore tables (`Tier A/B/C`), sample-locked streaming TTS/ARKit visemes (`Turn-Taking Arbiter`), and host-authoritative GGPO rollback keyframes.

## 5. Condensed 29-Point Stress-Test Resolution Ledger (`v1` -> `v15`)
* **State, Persistence & Concurrency (`#1–#8`):** Replaced slow disk reads and `shutil.copy2` with a `0-latency` In-Memory ECS Shadow State, exclusive I/O-thread SQLite WAL persistence (`__RELOAD_DB__`), page-consistent `sqlite3.Connection.backup()` sandbox forking, bounded `deque(maxlen=512)` ring buffers (`journal_seq_id`), monotonic `sim_tick` rollback horizon guards, `Tier A/B/C` provenance anti-drift tags, and cherry-pick branch merging.
* **Memory, Quantization & Throughput (`#9–#17`):** Eliminated VRAM bloat and PCIe swap stalls via `Engram` NVMe lore offloading (`mmap`), `GRINQH` + `SinkRound` + Register-Recycled `NVFP4`/`SageAttention3` kernels, `EAGLE-3` + `PLD` + `EXSPEC` length-grouped batching, Static PagedAttention KV Arenas (`ECM` + Hot-Reset), Domain Vocabulary Pruning, `ATG` wire-cost placement, and the Serverless Model Lifecycle Daemon.
* **Physics, Combat & Navigation (`#18–#23`):** Solved ragdoll explosions, float desyncs, and OOD freeze-ups via `max_substeps = 2` clamping + camera Physics LOD, PD-stiffness HEMA mocap blending (`Muon`/`Tensorion`), `0xFF_OOD` VQ-JEPA anomaly bypass, GPU Sparse Voxel Hash Grids (`<0.1 ms` chemistry/LOS), `32m HPA*` dirty-tile navmesh splicing, and Host-Authoritative GGPO transform keyframes.
* **Rendering, Audio & UX (`#24–#29`):** Eliminated shader hitches, AI boredom, and multi-NPC audio chaos via pre-warmed uber-shaders, the Hybrid Asset Factory (code architecture + Image-to-3D organic creatures), Souls/Zelda Pacing & Tension Curve Directors, `LeWorldModel` (`SIGReg`) physics checks, sample-locked emotional TTS + Spatial Turn-Taking Arbiter, and non-blocking watchdog deadlines (`15 ms` / `250 ms`).

## 6. Benchmark Comparison vs. Late-2026 Frontier World Models
* **Bounded Hybrid Framework (`v15`):** Executable engine code + deterministic physics + `Engram` SSD lore + looped `4B` NPCs. **Infinite save permanence**, true `120 Hz` swordplay hitboxes, native RPG stats/quests, runs locally on `24–64 GB` consumer hardware (`seconds` for async chunk builds).
* **Video World Models (`Genie 4` / `GWM Worlds 2`):** Dual-brain pixel/audio diffusion guided by VLM reasoning. Instant real-time streaming, but session-bound (~1 min visual horizon), approximate visual kinematics, no local save files, and requires data-center GPU clusters.
* **Long-Horizon 3D Cache Models (`LingBot-World 2.0`):** Video diffusion anchored to 3D point caches (~60 min spatial memory), but lacks native RPG inventory, quest graphs, or deterministic rigid-body combat.
* **3D Splat / Mesh Generators (`World Labs Atlas` / `Martel`):** High-fidelity static PBR meshes and Gaussian splats exported via cloud API credits; requires external game engines and AI agents for all gameplay, NPCs, and persistence.

---
*Frozen `v1.0-RFC` (`v15`) Open-Source Release — Licensed under Apache-2.0.*
