"""
Utility functions for Dreamforge.
"""

import hashlib
import json
from typing import Any, Dict, List
from datetime import datetime


def generate_id(prefix: str, *components: str) -> str:
    """
    Generate unique ID from components.

    Args:
        prefix: ID prefix (e.g., "dream", "blueprint")
        *components: Components to hash

    Returns:
        ID string like "prefix_abc123"
    """
    data = ":".join(str(c) for c in components)
    hash_hex = hashlib.sha256(data.encode()).hexdigest()[:16]
    return f"{prefix}_{hash_hex}"


def timestamp_iso() -> str:
    """Get current timestamp in ISO format."""
    return datetime.utcnow().isoformat()


def safe_json_dumps(obj: Any) -> str:
    """JSON dumps with safe handling of numpy types."""
    import numpy as np

    class NumpyEncoder(json.JSONEncoder):
        def default(self, obj):
            if isinstance(obj, np.ndarray):
                return obj.tolist()
            if isinstance(obj, np.integer):
                return int(obj)
            if isinstance(obj, np.floating):
                return float(obj)
            return super().default(obj)

    return json.dumps(obj, cls=NumpyEncoder)


def filter_harmful_content(text: str) -> bool:
    """
    Simple filter for harmful product ideas.

    Returns:
        True if content should be vetoed, False if safe
    """
    harmful_keywords = [
        "weapon", "explosive", "drug", "poison",
        "medical device", "diagnostic", "cure",
        "illegal", "illicit"
    ]

    text_lower = text.lower()
    return any(keyword in text_lower for keyword in harmful_keywords)


def novelty_score(embedding1: List[float], embedding2: List[float]) -> float:
    """
    Compute novelty score between two embeddings.
    Uses cosine distance.
    """
    import numpy as np

    e1 = np.array(embedding1)
    e2 = np.array(embedding2)

    # Cosine similarity
    similarity = np.dot(e1, e2) / (np.linalg.norm(e1) * np.linalg.norm(e2))

    # Convert to distance (novelty)
    distance = 1.0 - similarity

    return float(distance)
