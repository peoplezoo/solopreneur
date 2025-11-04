"""
Dream Cycle Engine + Perturbation System
Performs N hallucination iterations with stochastic perturbations.
"""

import asyncio
import random
import hashlib
from typing import Dict, Any, List, Optional
import numpy as np

from vultr_client import VultrClient
from memory import MemoryManager


class DreamPerturbationEngine:
    """
    Controlled noise injection into memory vectors.
    Implements annealed Lévy noise + temporal phase shifts.
    """

    def __init__(self, alpha: float = 1.5, beta: float = 0.0):
        """
        Args:
            alpha: Lévy stability parameter (0 < alpha ≤ 2)
            beta: Lévy skewness parameter (-1 ≤ beta ≤ 1)
        """
        self.alpha = alpha
        self.beta = beta

    def perturb_vector(
        self,
        vector: np.ndarray,
        temperature: float = 1.0,
        time_phase: float = 0.0
    ) -> np.ndarray:
        """
        Apply Lévy noise + temporal phase shift to vector.

        Args:
            vector: Input embedding vector
            temperature: Noise magnitude (0.0 = no noise, 1.0 = high noise)
            time_phase: Temporal phase for oscillating perturbations (0.0-1.0)

        Returns:
            Perturbed vector
        """
        if temperature == 0.0:
            return vector

        # Lévy noise (simplified approximation)
        levy_noise = np.random.standard_cauchy(size=vector.shape) * temperature

        # Temporal phase modulation
        phase_modulation = np.sin(2 * np.pi * time_phase)

        # Apply perturbation
        perturbed = vector + (levy_noise * phase_modulation * 0.1)

        # Normalize
        norm = np.linalg.norm(perturbed)
        if norm > 0:
            perturbed = perturbed / norm

        return perturbed

    def anneal_temperature(self, cycle: int, max_cycles: int) -> float:
        """Compute annealed temperature for given cycle."""
        return 1.0 - (cycle / max_cycles) ** 0.5


class Dreamer:
    """
    Main dream cycle orchestrator.
    Generates hallucination candidates through iterative sampling.
    """

    def __init__(self):
        self.vultr = VultrClient()
        self.memory = MemoryManager()
        self.perturbation = DreamPerturbationEngine()

    async def run_cycle(
        self,
        seed: str,
        mood: Dict[str, float],
        constraints: Dict[str, Any],
        cycles: int = 3,
        temp_schedule: Optional[List[float]] = None
    ) -> List[Dict[str, Any]]:
        """
        Run N dream cycles, returning list of hallucination candidates.

        Args:
            seed: Initial concept seed text
            mood: Mood vector (e.g., {"nostalgic": 0.8, "biotech": 0.6})
            constraints: Product constraints (e.g., {"price_max": 50})
            cycles: Number of dream cycles
            temp_schedule: Optional temperature schedule (defaults to annealing)

        Returns:
            List of hallucination objects with {text, image_base64, embedding, trace_id}
        """
        print(f"[Dreamer] Starting {cycles} dream cycles for seed: {seed}")

        # Get initial embedding
        seed_embedding = await self.vultr.embed(seed)

        candidates = []

        for i in range(cycles):
            # Compute temperature
            if temp_schedule:
                temp = temp_schedule[i] if i < len(temp_schedule) else 1.0
            else:
                temp = self.perturbation.anneal_temperature(i, cycles)

            # Time phase (cycles through 0-1)
            time_phase = i / cycles

            print(f"[Dreamer] Cycle {i+1}/{cycles} (temp={temp:.3f}, phase={time_phase:.3f})")

            # Perturb embedding
            perturbed_embedding = self.perturbation.perturb_vector(
                seed_embedding,
                temperature=temp,
                time_phase=time_phase
            )

            # Generate hallucination
            hallucination = await self._generate_hallucination(
                seed=seed,
                embedding=perturbed_embedding,
                mood=mood,
                constraints=constraints,
                cycle=i
            )

            candidates.append(hallucination)

        print(f"[Dreamer] Generated {len(candidates)} candidates")
        return candidates

    async def _generate_hallucination(
        self,
        seed: str,
        embedding: np.ndarray,
        mood: Dict[str, float],
        constraints: Dict[str, Any],
        cycle: int
    ) -> Dict[str, Any]:
        """
        Generate single hallucination from perturbed embedding.

        Returns:
            Hallucination dict with text, image_base64, embedding, trace_id
        """
        # Build prompt with mood and constraints
        mood_str = ", ".join([f"{k}={v}" for k, v in mood.items()])
        constraint_str = ", ".join([f"{k}={v}" for k, v in constraints.items()])

        prompt = f"""You are a surreal product inventor dreaming up micro-products.

Seed concept: {seed}
Mood vector: {mood_str}
Constraints: {constraint_str}
Dream cycle: {cycle}

Invent a strange, tangible micro-product. Output:
1. Product name (one line)
2. Tagline (one line)
3. Description (2-3 sentences)
4. Key feature (one line)
5. Target price

Be weird, specific, and concrete. This is a hallucination — embrace novelty."""

        # Generate text
        text_output = await self.vultr.generate(
            prompt=prompt,
            params={
                "temperature": 0.9,
                "max_tokens": 300,
                "top_p": 0.95
            }
        )

        # TODO: Generate image (placeholder for now)
        image_base64 = None  # await self.vultr.generate_image(text_output)

        # Generate trace ID
        trace_id = hashlib.sha256(f"{seed}:{cycle}:{text_output}".encode()).hexdigest()[:16]

        # Compute novelty score (embedding distance from seed)
        halluc_embedding = await self.vultr.embed(text_output)
        novelty_score = float(np.linalg.norm(embedding - halluc_embedding))

        return {
            "trace_id": trace_id,
            "cycle": cycle,
            "text": text_output,
            "image_base64": image_base64,
            "embedding": halluc_embedding.tolist(),
            "novelty_score": novelty_score,
            "mood": mood,
            "constraints": constraints,
        }
