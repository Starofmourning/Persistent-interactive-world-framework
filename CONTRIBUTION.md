# Contributing to Persistent Interactive World Framework (`v15` / `v1.0-RFC`)

Thank you for helping build a local-first, hardware-aware persistent world engine! All contributions are licensed under **Apache-2.0**.

## Five Non-Negotiable Architectural Invariants
1. **Deterministic Core Owns Ground Truth:** Physics, hitboxes, inventory, and quest flags live in deterministic engine code (`Jolt` / `Godot 4` / `Bevy`) and the `In-Memory ECS + SQLite WAL` state—never inside video diffusion weights.
2. **Zero-Trust State Proposals:** AI models never mutate world state directly. All LLM actions must pass `PROPOSAL_JSON_SCHEMA` (`XGrammar` FSM mask) and validate inside `AtomicWorldRuntime`.
3. **Preserve the Three-Tier Integrity Slider:** Keep `Strict Canonical`, `Adaptive Lore-Healing`, and `Unbound TABS Chaos` cleanly separated via `sqlite3.Connection.backup()` sandbox branching.
4. **Enforce Runtime Governors:** Respect the `75%` VRAM watermark (`3 GB` safety floor), `max_substeps = 2` physics clamping, exclusive I/O-thread SQLite access, and non-blocking watchdog timeouts (`15 ms` combat / `250 ms` dialogue).
5. **Clean-Room Assets Only:** Never commit copyrighted game binaries, ripped meshes, or DRM/anti-cheat bypass tools.

## Milestone 1–4 Roadmap (Where to Jump In)
* **Milestone 1 (Engine & Local LLM Bridge):** Connect `seed_harness.py` to **Godot 4** (`120 Hz` Jolt Physics) and a local `llama.cpp` server (`Dory 2.0 4B` + `XGrammar` + `Q8_0` KV cache).
* **Milestone 2 (Async World Architect & Compiler Gate):** Wire `Qwen3-Coder-Next` or `Devstral Small 2` to headless **Blender MCP** (`bpy`), `32m HPA*` dirty-tile navmesh splicing, pre-warmed uber-shaders, and the `15M` `LeWorldModel` physics check.
* **Milestone 3 (VQ-JEPA & Kinematic-RL Combat):** Implement `H-JEPA` (`20–30 Hz`) + `256-Token VQ-Codebook` (`0xFF_OOD` bypass) and PD-blended `Muon` RL HEMA swordplay.
* **Milestone 4 (Engram Lore, Streaming TTS & GGPO):** Add `mmap` NVMe `Engram` lore tables, sample-locked emotional TTS/ARKit visemes, and host-authoritative GGPO rollback keyframes.

See `ARCHITECTURE_v15.md` for the full technical specification and 29-point stress-test ledger.
