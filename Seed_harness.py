#!/usr/bin/env python3
"""
Persistent Interactive World Framework — Reference Seed Harness (v1.0-RFC / v14)
Zero-dependency Python 3.10+ reference runtime demonstrating:
  1. 0-Latency In-Memory ECS Shadow State + Exclusive I/O-Thread SQLite WAL Journal
  2. Atomic Single-Writer Zero-Trust Proposal Validation & Double-Spend Protection
  3. Monotonic sim_tick Rollback Horizon Guard & Non-Blocking Watchdog Deadlines
  4. Three-Tier Simulation Integrity Slider (Canonical / Lore-Healing / TABS Chaos)
  5. Safe Online WAL Backup Forking (conn.backup) & Provenance Cherry-Pick Promotion
"""

from __future__ import annotations

import collections
import concurrent.futures
import copy
import enum
import json
import os
import queue
import sqlite3
import tempfile
import threading
from dataclasses import dataclass
from typing import Any, Deque, Dict, Optional, Tuple


PROPOSAL_JSON_SCHEMA: Dict[str, Any] = {
    "type": "object",
    "required": ["proposal_id", "sim_tick", "actor_id", "action", "vq_affordance_id", "payload"],
    "additionalProperties": False,
    "properties": {
        "proposal_id": {"type": "string", "minLength": 4, "maxLength": 64},
        "sim_tick": {"type": "integer", "minimum": 0},
        "actor_id": {"type": "string", "minLength": 2, "maxLength": 64},
        "action": {
            "type": "string",
            "enum": ["transfer_item", "spawn_entity", "adjust_reputation"],
        },
        "vq_affordance_id": {"type": "integer", "minimum": 0, "maximum": 255},
        "payload": {"type": "object"},
    },
}


class IntegrityTier(enum.IntEnum):
    STRICT_CANONICAL = 1
    ADAPTIVE_LORE_HEAL = 2
    UNBOUND_TABS_CHAOS = 3


class ProvenanceTier(str, enum.Enum):
    TIER_A_IMMUTABLE_BIBLE = "TIER_A"
    TIER_B_ENGINE_VERIFIED = "TIER_B"
    TIER_C_PARADOX_HEARSAY = "TIER_C"


@dataclass
class StateProposal:
    proposal_id: str
    sim_tick: int
    actor_id: str
    action: str
    payload: Dict[str, Any]
    vq_affordance_id: int = 0x10


@dataclass
class ProposalReceipt:
    proposal_id: str
    accepted: bool
    reason: str
    journal_seq_id: int
    sim_tick: int
    provenance: ProvenanceTier
    ood_override_triggered: bool = False
    lore_patch_note: Optional[str] = None


class AtomicWorldRuntime:
    MAX_ROLLBACK_WINDOW = 120

    def __init__(self, base_dir: str) -> None:
        self.base_dir = base_dir
        self.canonical_path = os.path.join(base_dir, "world_canonical.db")
        self.sandbox_path = os.path.join(base_dir, "world_sandbox_branch.db")
        self.active_db_path = self.canonical_path

        self.tier = IntegrityTier.STRICT_CANONICAL
        self.current_tick = 0
        self.journal_seq_id = 0

        self._state_lock = threading.RLock()
        self.entities: Dict[str, Dict[str, Any]] = {}
        self.inventories: Dict[Tuple[str, str], int] = {}
        self.reputations: Dict[Tuple[str, str], int] = {}
        self.chronicle: Deque[Dict[str, Any]] = collections.deque(maxlen=512)

        self._proposal_queue: queue.Queue[Tuple[str, Any, Optional[concurrent.futures.Future]]] = queue.Queue()
        self._wal_queue: queue.Queue[Tuple[str, Any]] = queue.Queue()
        self._running = True

        self._seed_canonical_world()
        self._bootstrap_disk_sync(self.canonical_path)

        self._writer_thread = threading.Thread(
            target=self._single_writer_loop, name="ECS-AtomicWriter", daemon=True
        )
        self._io_thread = threading.Thread(
            target=self._exclusive_sqlite_io_loop, name="SQLite-ExclusiveIO", daemon=True
        )
        self._writer_thread.start()
        self._io_thread.start()

    def _seed_canonical_world(self) -> None:
        with self._state_lock:
            self.entities = {
                "player_1": {"name": "Warden Aldric", "era": "medieval", "hp": 100, "provenance": ProvenanceTier.TIER_A_IMMUTABLE_BIBLE.value},
                "npc_blacksmith": {"name": "Master Torin", "era": "medieval", "hp": 120, "provenance": ProvenanceTier.TIER_A_IMMUTABLE_BIBLE.value},
                "npc_guard_01": {"name": "Vanguard Sera", "era": "medieval", "hp": 110, "provenance": ProvenanceTier.TIER_A_IMMUTABLE_BIBLE.value},
            }
            self.inventories = {
                ("player_1", "gold_coin"): 50,
                ("npc_blacksmith", "iron_longsword"): 1,
                ("npc_blacksmith", "tower_shield"): 2,
            }
            self.reputations = {("player_1", "ironhold_guild"): 15}

    def _snapshot_ecs_locked(self) -> Dict[str, Any]:
        return {
            "entities": copy.deepcopy(self.entities),
            "inventories": {f"{k[0]}::{k[1]}": v for k, v in self.inventories.items()},
            "reputations": {f"{k[0]}::{k[1]}": v for k, v in self.reputations.items()},
        }

    def _bootstrap_disk_sync(self, db_path: str) -> None:
        conn = sqlite3.connect(db_path)
        try:
            conn.execute("PRAGMA journal_mode=WAL;")
            conn.execute("PRAGMA synchronous=NORMAL;")
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS entities (entity_id TEXT PRIMARY KEY, data_json TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS inventories (owner_id TEXT NOT NULL, item_id TEXT NOT NULL, qty INTEGER NOT NULL, PRIMARY KEY (owner_id, item_id));
                CREATE TABLE IF NOT EXISTS reputations (actor_id TEXT NOT NULL, faction_id TEXT NOT NULL, score INTEGER NOT NULL, PRIMARY KEY (actor_id, faction_id));
                CREATE TABLE IF NOT EXISTS chronicle_journal (seq_id INTEGER PRIMARY KEY, sim_tick INTEGER NOT NULL, proposal_id TEXT NOT NULL, action TEXT NOT NULL, provenance TEXT NOT NULL, summary TEXT NOT NULL);
                """
            )
            with self._state_lock:
                conn.execute("DELETE FROM entities;")
                conn.execute("DELETE FROM inventories;")
                conn.execute("DELETE FROM reputations;")
                for eid, edata in self.entities.items():
                    conn.execute("INSERT INTO entities (entity_id, data_json) VALUES (?, ?);", (eid, json.dumps(edata)))
                for (oid, iid), qty in self.inventories.items():
                    conn.execute("INSERT INTO inventories (owner_id, item_id, qty) VALUES (?, ?, ?);", (oid, iid, qty))
                for (aid, fid), score in self.reputations.items():
                    conn.execute("INSERT INTO reputations (actor_id, faction_id, score) VALUES (?, ?, ?);", (aid, fid, score))
            conn.commit()
        finally:
            conn.close()

    def get_item_qty(self, owner_id: str, item_id: str) -> int:
        with self._state_lock:
            return self.inventories.get((owner_id, item_id), 0)

    def get_entity(self, entity_id: str) -> Optional[Dict[str, Any]]:
        with self._state_lock:
            ent = self.entities.get(entity_id)
            return copy.deepcopy(ent) if ent else None

    def advance_tick(self, steps: int = 1) -> int:
        with self._state_lock:
            self.current_tick += steps
            return self.current_tick
                try:
                    op, data = self._wal_queue.get(timeout=0.25)
                except queue.Empty:
                    conn.commit()
                    continue
                if op == "STOP":
                    conn.commit()
                    break
                elif op == "WRITE_MUTATION":
                    e, snap = data["entry"], data["snapshot"]
                    conn.execute(
                        "INSERT OR REPLACE INTO chronicle_journal VALUES (?, ?, ?, ?, ?, ?);",
                        (e["seq_id"], e["sim_tick"], e["proposal_id"], e["action"], e["provenance"], e["summary"]),
                    )
                    conn.execute("DELETE FROM entities;")
                    for eid, edata in snap["entities"].items():
                        conn.execute("INSERT INTO entities VALUES (?, ?);", (eid, json.dumps(edata)))
                    conn.execute("DELETE FROM inventories;")
                    for k, qty in snap["inventories"].items():
                        oid, iid = k.split("::", 1)
                        conn.execute("INSERT INTO inventories VALUES (?, ?, ?);", (oid, iid, qty))
                    conn.execute("DELETE FROM reputations;")
                    for k, score in snap["reputations"].items():
                        aid, fid = k.split("::", 1)
                        conn.execute("INSERT INTO reputations VALUES (?, ?, ?);", (aid, fid, score))
                    conn.commit()
                elif op == "FORK_SANDBOX":
                    conn.commit()
                    conn.execute("PRAGMA wal_checkpoint(TRUNCATE);")
                    dst = self._open_wal_conn(self.sandbox_path)
                    conn.backup(dst)
                    conn.close()
                    conn = dst
                    data.set()
                elif op == "PROMOTE_TO_CANONICAL":
                    conn.commit()
                    can = self._open_wal_conn(self.canonical_path)
                    can.execute("INSERT OR REPLACE INTO entities VALUES (?, ?);", (data["entity_id"], json.dumps(data["data"])))
                    can.commit()
                    can.close()
                    data["ack"].set()
                elif op == "RELOAD_CANONICAL":
                    conn.commit()
                    conn.close()
                    conn = self._open_wal_conn(self.canonical_path)
                    data["out"]["entities"] = {eid: json.loads(raw) for eid, raw in conn.execute("SELECT entity_id, data_json FROM entities;")}
                    data["out"]["inventories"] = {(oid, iid): int(qty) for oid, iid, qty in conn.execute("SELECT owner_id, item_id, qty FROM inventories;")}
                    data["out"]["reputations"] = {(aid, fid): int(score) for aid, fid, score in conn.execute("SELECT actor_id, faction_id, score FROM reputations;")}
                    data["ack"].set()
        finally:
            conn.close()
    @staticmethod
    def _open_wal_conn(path: str) -> sqlite3.Connection:
        c = sqlite3.connect(path)
        c.execute("PRAGMA journal_mode=WAL;")
        c.execute("PRAGMA synchronous=NORMAL;")
        return c


def run_verification_suite() -> None:
    print("=== Persistent Interactive World Framework — v1.0-RFC (v14) Seed Harness ===\n")
    with tempfile.TemporaryDirectory() as tmpdir:
        rt = AtomicWorldRuntime(tmpdir)
        try:
            t1 = rt.advance_tick(10)
            p1 = StateProposal("prop_buy_player", t1, "player_1", "transfer_item", {"from": "npc_blacksmith", "to": "player_1", "item_id": "iron_longsword", "qty": 1, "gold_cost": 30})
            p2 = StateProposal("prop_buy_guard", t1, "npc_guard_01", "transfer_item", {"from": "npc_blacksmith", "to": "npc_guard_01", "item_id": "iron_longsword", "qty": 1, "gold_cost": 0})
            with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
                r1, r2 = pool.submit(rt.submit_proposal, p1).result(), pool.submit(rt.submit_proposal, p2).result()
            print(f"[1] Race Test -> Player={r1.accepted} ({r1.reason}) | Guard={r2.accepted} ({r2.reason})")

            t2 = rt.advance_tick(5)
            r_block = rt.submit_proposal(StateProposal("prop_mech_t1", t2, "player_1", "spawn_entity", {"entity_id": "boss_siege_mech", "name": "Titan-IX Mech", "era": "scifi", "hp": 5000}, 0xFF))
            print(f"[2] Tier 1 Canonical Mech -> accepted={r_block.accepted} ({r_block.reason})")

            print(f"[3] {rt.set_integrity_tier(IntegrityTier.ADAPTIVE_LORE_HEAL)}")
            t3 = rt.advance_tick(5)
            r_heal = rt.submit_proposal(StateProposal("prop_mech_t2", t3, "player_1", "spawn_entity", {"entity_id": "boss_siege_mech", "name": "Titan-IX Mech", "era": "scifi", "hp": 5000}, 0xFF))
            print(f"    Tier 2 Mech -> accepted={r_heal.accepted}, OOD={r_heal.ood_override_triggered} | {r_heal.lore_patch_note}")

            t4 = rt.advance_tick(5)
            rt.submit_proposal(StateProposal("prop_knight", t4, "player_1", "spawn_entity", {"entity_id": "boss_ash_knight", "name": "Sir Vaelen", "era": "medieval", "hp": 850, "curated_registry": True}))
            print(f"[4] Promote TIER_C Mech -> {rt.promote_entity_to_canonical('boss_siege_mech')}")
            print(f"    Promote TIER_B Knight -> {rt.promote_entity_to_canonical('boss_ash_knight')}")

            print(f"[5] {rt.reset_to_canonical()}")
            print(f"    Mech exists={rt.get_entity('boss_siege_mech') is not None} | Knight exists={rt.get_entity('boss_ash_knight') is not None} | Gold={rt.get_item_qty('player_1', 'gold_coin')}")
        finally:
            rt.shutdown()


if __name__ == "__main__":
    run_verification_suite()
