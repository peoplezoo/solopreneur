"""
Chronosynaptic Dreamforge — Main MCP Server Entry
Raindrop MCP server orchestrating dream cycles, crystallization, and manifestation.
"""

import asyncio
from typing import Dict, Any, List, Optional
import json

# MCP imports (Raindrop)
# from raindrop_mcp import Server, Tool, Resource

from dreamer import Dreamer
from crystallizer import Crystallizer
from manifestor import Manifestor
from memory import MemoryManager
from db import DatabaseManager


class DreamforgeServer:
    """
    Main orchestrator for Chronosynaptic Dreamforge.
    Exposes MCP tools for dream cycles, crystallization, and manifestation.
    """

    def __init__(self):
        self.dreamer = Dreamer()
        self.crystallizer = Crystallizer()
        self.manifestor = Manifestor()
        self.memory = MemoryManager()
        self.db = DatabaseManager()

    async def initialize(self):
        """Initialize all components and connections."""
        await self.memory.connect()
        await self.db.connect()
        print("[Dreamforge] Server initialized")

    async def run_dream_pipeline(
        self,
        seed: str,
        mood_vector: Dict[str, Any],
        constraint_vector: Dict[str, Any],
        num_cycles: int = 3
    ) -> Dict[str, Any]:
        """
        Full pipeline: dream → crystallize → manifest.

        Args:
            seed: Initial concept seed
            mood_vector: Mood constraints (e.g., {"nostalgic": 0.8, "biotech": 0.6})
            constraint_vector: Product constraints (e.g., {"price_max": 50, "form": "pocket"})
            num_cycles: Number of dream cycles to run

        Returns:
            Result dict with URLs, memory traces, and metadata
        """
        print(f"[Pipeline] Starting dream pipeline: {seed}")

        # Phase 1: Dream
        candidates = await self.dreamer.run_cycle(
            seed=seed,
            mood=mood_vector,
            constraints=constraint_vector,
            cycles=num_cycles
        )

        # Phase 2: Crystallize
        blueprint = await self.crystallizer.select_and_compile(candidates)

        # Phase 3: Manifest
        manifest_result = await self.manifestor.deploy_blueprint(blueprint)

        # Phase 4: Persist
        await self._persist_experiment(seed, candidates, blueprint, manifest_result)

        return {
            "seed": seed,
            "num_dreams": len(candidates),
            "blueprint": blueprint,
            "deployed_urls": manifest_result["urls"],
            "memory_trace_id": manifest_result["trace_id"],
        }

    async def _persist_experiment(
        self,
        seed: str,
        candidates: List[Dict[str, Any]],
        blueprint: Dict[str, Any],
        manifest_result: Dict[str, Any]
    ):
        """Persist all artifacts to SmartMemory and SmartSQL."""
        # Store dream traces
        for candidate in candidates:
            await self.memory.store_dream(candidate)

        # Store blueprint
        await self.memory.store_blueprint(blueprint)

        # Store experiment metadata
        await self.db.insert_experiment({
            "seed": seed,
            "num_candidates": len(candidates),
            "blueprint_id": blueprint["id"],
            "deployed_url": manifest_result["urls"]["landing"],
            "trace_id": manifest_result["trace_id"],
        })


async def main():
    """Entry point for MCP server."""
    server = DreamforgeServer()
    await server.initialize()

    # TODO: Register MCP tools and start server
    print("[Dreamforge] Ready for dream cycles...")

    # Keep server running
    await asyncio.Event().wait()


if __name__ == "__main__":
    asyncio.run(main())
