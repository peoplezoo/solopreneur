"""
Morphic Consolidator + Blueprint Generator
Merges hallucination traces and compiles executable blueprints.
"""

import asyncio
from typing import Dict, Any, List, Optional
import numpy as np
from sklearn.cluster import DBSCAN
import json
import hashlib


class MorphicConsolidator:
    """
    Topological clustering of hallucination traces.
    Uses DBSCAN to find stable motifs across dream cycles.
    """

    def __init__(self, eps: float = 0.3, min_samples: int = 2):
        """
        Args:
            eps: DBSCAN epsilon (max distance between samples)
            min_samples: Minimum samples per cluster
        """
        self.eps = eps
        self.min_samples = min_samples

    def cluster_candidates(
        self,
        candidates: List[Dict[str, Any]]
    ) -> Dict[int, List[Dict[str, Any]]]:
        """
        Cluster candidates by embedding similarity.

        Returns:
            Dict mapping cluster_id -> list of candidates
        """
        if len(candidates) < 2:
            return {0: candidates}

        # Extract embeddings
        embeddings = np.array([c["embedding"] for c in candidates])

        # Cluster
        clustering = DBSCAN(eps=self.eps, min_samples=self.min_samples, metric='cosine')
        labels = clustering.fit_predict(embeddings)

        # Group by cluster
        clusters = {}
        for idx, label in enumerate(labels):
            cluster_id = int(label)
            if cluster_id not in clusters:
                clusters[cluster_id] = []
            clusters[cluster_id].append(candidates[idx])

        print(f"[Consolidator] Found {len(clusters)} clusters from {len(candidates)} candidates")
        return clusters

    def select_representative(
        self,
        cluster: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Select representative candidate from cluster.
        Chooses candidate with highest novelty score.
        """
        return max(cluster, key=lambda c: c["novelty_score"])


class Crystallizer:
    """
    Blueprint generator from selected hallucinations.
    Produces executable specs for manifestation.
    """

    def __init__(self):
        self.consolidator = MorphicConsolidator()

    async def select_and_compile(
        self,
        candidates: List[Dict[str, Any]],
        select_mode: str = "top_novelty"
    ) -> Dict[str, Any]:
        """
        Select best hallucination and compile into blueprint.

        Args:
            candidates: List of hallucination dicts
            select_mode: Selection strategy ("top_novelty", "cluster_best", "random")

        Returns:
            Blueprint JSON with title, hero_image, description, checkout_amount, deploy_script
        """
        print(f"[Crystallizer] Compiling blueprint from {len(candidates)} candidates")

        if not candidates:
            raise ValueError("No candidates to crystallize")

        # Select candidate
        if select_mode == "top_novelty":
            selected = max(candidates, key=lambda c: c["novelty_score"])
        elif select_mode == "cluster_best":
            clusters = self.consolidator.cluster_candidates(candidates)
            # Pick largest cluster
            largest_cluster = max(clusters.values(), key=len)
            selected = self.consolidator.select_representative(largest_cluster)
        elif select_mode == "random":
            import random
            selected = random.choice(candidates)
        else:
            selected = candidates[0]

        print(f"[Crystallizer] Selected candidate: {selected['trace_id']}")

        # Parse product info from text
        product_info = self._parse_product_info(selected["text"])

        # Build blueprint
        blueprint_id = hashlib.sha256(
            f"{selected['trace_id']}:{product_info['title']}".encode()
        ).hexdigest()[:16]

        blueprint = {
            "id": blueprint_id,
            "trace_id": selected["trace_id"],
            "title": product_info["title"],
            "tagline": product_info["tagline"],
            "description": product_info["description"],
            "key_feature": product_info["key_feature"],
            "price": product_info["price"],
            "hero_image_base64": selected["image_base64"],
            "checkout_amount": product_info["price"] * 100,  # cents
            "deploy_script": self._generate_deploy_script(product_info),
            "metadata": {
                "novelty_score": selected["novelty_score"],
                "cycle": selected["cycle"],
                "mood": selected["mood"],
                "constraints": selected["constraints"],
            }
        }

        print(f"[Crystallizer] Blueprint compiled: {blueprint['title']}")
        return blueprint

    def _parse_product_info(self, text: str) -> Dict[str, Any]:
        """
        Parse structured product info from hallucination text.

        Expected format:
        1. Product name: ...
        2. Tagline: ...
        3. Description: ...
        4. Key feature: ...
        5. Target price: $XX
        """
        lines = text.strip().split("\n")

        info = {
            "title": "Unnamed Product",
            "tagline": "A surreal micro-product",
            "description": "Generated from the dream cycles.",
            "key_feature": "Novel functionality",
            "price": 29,
        }

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Try to extract fields
            if "product name" in line.lower() or line.startswith("1."):
                info["title"] = line.split(":", 1)[-1].strip() if ":" in line else line[2:].strip()
            elif "tagline" in line.lower() or line.startswith("2."):
                info["tagline"] = line.split(":", 1)[-1].strip() if ":" in line else line[2:].strip()
            elif "description" in line.lower() or line.startswith("3."):
                info["description"] = line.split(":", 1)[-1].strip() if ":" in line else line[2:].strip()
            elif "key feature" in line.lower() or "feature" in line.lower() or line.startswith("4."):
                info["key_feature"] = line.split(":", 1)[-1].strip() if ":" in line else line[2:].strip()
            elif "price" in line.lower() or line.startswith("5."):
                # Extract price
                import re
                price_match = re.search(r'\$?(\d+)', line)
                if price_match:
                    info["price"] = int(price_match.group(1))

        return info

    def _generate_deploy_script(self, product_info: Dict[str, Any]) -> str:
        """Generate deployment script commands."""
        return f"""
# Deploy {product_info['title']}
cd web/template
python render.py --title "{product_info['title']}" --tagline "{product_info['tagline']}"
netlify deploy --prod
        """.strip()
