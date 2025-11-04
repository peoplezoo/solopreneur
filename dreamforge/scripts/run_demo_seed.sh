#!/bin/bash
#
# Chronosynaptic Dreamforge — Demo Harness Script
# Runs full pipeline: dream → crystallize → manifest
#

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Banner
echo -e "${PURPLE}"
echo "╔══════════════════════════════════════════════════════════╗"
echo "║                                                          ║"
echo "║     🌀  CHRONOSYNAPTIC DREAMFORGE  🌀                   ║"
echo "║                                                          ║"
echo "║     Dream → Crystallize → Manifest → Ship               ║"
echo "║                                                          ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo -e "${NC}"
echo

# Check if we're in the right directory
if [ ! -d "server" ]; then
    echo -e "${RED}Error: Must run from dreamforge/ directory${NC}"
    exit 1
fi

# Check Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: Python 3 not found${NC}"
    exit 1
fi

echo -e "${CYAN}[Dreamforge] Initializing...${NC}"
echo

# Create demo seed
SEED="${1:-nostalgic pocket biotech device}"
NUM_CYCLES="${2:-3}"

echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}SEED:${NC} $SEED"
echo -e "${YELLOW}CYCLES:${NC} $NUM_CYCLES"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo

# Run Python demo
cd server

cat > /tmp/dreamforge_demo.py << 'PYTHON_EOF'
import asyncio
import sys
import json

# Add parent dir to path
sys.path.insert(0, '.')

from main import DreamforgeServer


async def run_demo(seed: str, num_cycles: int):
    """Run full demo pipeline."""

    print("\n🌀 \033[1;35m[Phase 1: DREAM]\033[0m")
    print("━" * 60)

    server = DreamforgeServer()
    await server.initialize()

    # Mood and constraints
    mood_vector = {
        "nostalgic": 0.8,
        "biotech": 0.7,
        "playful": 0.5
    }

    constraint_vector = {
        "price_max": 50,
        "form_factor": "pocket",
        "target_market": "solopreneur"
    }

    print(f"\n📝 Mood Vector:")
    for k, v in mood_vector.items():
        print(f"   {k}: {v}")

    print(f"\n🎯 Constraints:")
    for k, v in constraint_vector.items():
        print(f"   {k}: {v}")

    print("\n⚡ Starting dream cycles...\n")

    # Run pipeline
    result = await server.run_dream_pipeline(
        seed=seed,
        mood_vector=mood_vector,
        constraint_vector=constraint_vector,
        num_cycles=num_cycles
    )

    # Display results
    print("\n✨ \033[1;36m[Phase 4: RESULT]\033[0m")
    print("━" * 60)

    print(f"\n🎨 Blueprint: \033[1m{result['blueprint']['title']}\033[0m")
    print(f"💫 Tagline: {result['blueprint']['tagline']}")
    print(f"💰 Price: ${result['blueprint']['price']}")
    print(f"🔬 Novelty Score: {result['blueprint']['metadata']['novelty_score']:.3f}")
    print(f"🔗 Landing Page: \033[4m{result['deployed_urls']['landing']}\033[0m")
    print(f"💳 Checkout: \033[4m{result['deployed_urls']['checkout']}\033[0m")

    if result['deployed_urls']['audio']:
        print(f"🎤 Voice Narration: \033[4m{result['deployed_urls']['audio']}\033[0m")

    print(f"\n📊 Memory Trace: {result['memory_trace_id']}")
    print(f"🧬 Dreams Generated: {result['num_dreams']}")

    print("\n━" * 60)
    print("\033[1;32m✅ Dream cycle complete!\033[0m")
    print("━" * 60)

    # Save result to JSON
    with open('/tmp/dreamforge_result.json', 'w') as f:
        # Convert to serializable format
        serializable_result = {
            "seed": result["seed"],
            "num_dreams": result["num_dreams"],
            "blueprint": {
                "id": result["blueprint"]["id"],
                "title": result["blueprint"]["title"],
                "tagline": result["blueprint"]["tagline"],
                "price": result["blueprint"]["price"],
                "novelty_score": result["blueprint"]["metadata"]["novelty_score"],
            },
            "deployed_urls": result["deployed_urls"],
            "memory_trace_id": result["memory_trace_id"],
        }
        json.dump(serializable_result, f, indent=2)

    print(f"\n💾 Results saved to: /tmp/dreamforge_result.json")


if __name__ == "__main__":
    seed = sys.argv[1] if len(sys.argv) > 1 else "nostalgic pocket biotech device"
    num_cycles = int(sys.argv[2]) if len(sys.argv) > 2 else 3

    asyncio.run(run_demo(seed, num_cycles))
PYTHON_EOF

# Run the demo
echo -e "${GREEN}▶ Running demo pipeline...${NC}"
echo

python3 /tmp/dreamforge_demo.py "$SEED" "$NUM_CYCLES"

# Check if result exists
if [ -f /tmp/dreamforge_result.json ]; then
    echo
    echo -e "${PURPLE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${PURPLE}                    NEXT STEPS                            ${NC}"
    echo -e "${PURPLE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo
    echo "1. Open the landing page URL in your browser"
    echo "2. View the full result JSON: cat /tmp/dreamforge_result.json"
    echo "3. Run another dream cycle with a new seed:"
    echo "   ./scripts/run_demo_seed.sh \"your seed here\" 3"
    echo
    echo -e "${CYAN}🌀 Next dream queued...${NC}"
    echo
fi

# Cleanup
rm -f /tmp/dreamforge_demo.py

cd ..
