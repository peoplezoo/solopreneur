# 🌀 Chronosynaptic Dreamforge

**An autonomous "dreaming" agent that invents, prototypes, and markets surreal micro-products.**

Dream → Crystallize → Manifest → Ship — all autonomous.

---

## Concept

Chronosynaptic Dreamforge runs iterative simulated hallucinations (**dream cycles**) to generate novel product concepts. It consolidates emergent ideas into executable blueprints, then manifests them as live artifacts: landing pages, Stripe checkouts, demo videos, and cold outreach campaigns.

**One operator. Infinite creative production.**

---

## Why This Wins

- **Weird Novelty:** Not just text generation — outputs tangible artifacts (deployed sites, payment flows, voice narrations)
- **Demonstrable Pipeline:** Dream → Crystallize → Act → Ship — visible in a 3-minute demo
- **Full-Stack Tech Integration:**
  - Raindrop SmartMemory + SmartSQL + SmartInference
  - Vultr GPU endpoints for heavy multimodal generation
  - ElevenLabs voice for dream narrations
  - Netlify + Stripe for instant market deployment
- **Solopreneur Superpower:** Compounding creative production and execution from a single agent

---

## Architecture

### Core Pipeline

```
┌─────────────┐
│   SEED      │  User supplies mood + constraint vector
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   DREAM     │  N hallucination cycles with stochastic perturbations
└──────┬──────┘  (Lévy noise + temporal phase shifts on embeddings)
       │
       ▼
┌─────────────┐
│ CRYSTALLIZE │  Morphic consolidation: topological clustering → blueprint
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  MANIFEST   │  Deploy landing page, Stripe checkout, ElevenLabs voice
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  PERSIST    │  Store to SmartMemory + SmartSQL, update priors
└─────────────┘
```

### Key Components

| Component | Purpose |
|-----------|---------|
| **Dream Perturbation Engine** | Injects Lévy noise + temporal phase shifts into memory vectors to generate radical concept variations |
| **Morphic Consolidator** | Uses DBSCAN topological clustering to find stable motifs across dream traces |
| **Manifestor** | Deploys blueprints to Netlify, creates Stripe test checkouts, generates ElevenLabs narrations |
| **SmartMemory Manager** | Stores dream traces, blueprints, evolved priors across 4 SmartBuckets (Artifacts, Interfaces, Stories, Pricing) |
| **SmartSQL Database** | Timeline, experiment metadata, conversion tracking |
| **Vultr Client** | Multimodal inference (text embeddings, LLM generation, image generation) |

---

## Tech Stack

- **Raindrop MCP:** SmartMemory, SmartBuckets, SmartSQL, SmartInference
- **Vultr:** GPU inference endpoints (text embeddings, LLM, image generation)
- **ElevenLabs:** Voice narration for product demos
- **Netlify:** Static site deployment
- **Stripe:** Test-mode payment checkout
- **Python 3.10+:** asyncio, numpy, scikit-learn, jinja2

---

## Project Structure

```
dreamforge/
├── server/
│   ├── main.py              # MCP server orchestrator
│   ├── dreamer.py           # Dream cycle engine + perturbation
│   ├── crystallizer.py      # Morphic consolidator + blueprint generator
│   ├── manifestor.py        # Deployment engine (Netlify, Stripe, ElevenLabs)
│   ├── memory.py            # SmartMemory wrapper
│   ├── db.py                # SmartSQL wrapper
│   ├── vultr_client.py      # Vultr inference client
│   ├── utils.py             # Utility functions
│   └── requirements.txt     # Python dependencies
├── infra/
│   ├── raindrop-config.json # Raindrop MCP configuration
│   ├── vultr-config.json    # Vultr API configuration
│   ├── netlify.toml         # Netlify deploy config
│   └── stripe_stub.env      # Stripe test keys (template)
├── web/
│   ├── template/
│   │   └── landing.html     # Jinja template for product pages
│   └── static/              # Generated landing pages
├── demos/
│   ├── demo_script.md       # 3-minute demo script
│   └── demo_video_storyboard.md
└── README.md
```

---

## Quick Start

### 1. Install Dependencies

```bash
cd dreamforge/server
pip install -r requirements.txt
```

### 2. Configure Environment

Copy and configure API keys:

```bash
cp infra/stripe_stub.env .env
```

Edit `.env`:
```bash
VULTR_API_KEY=your_vultr_api_key
VULTR_INFERENCE_ENDPOINT=https://api.vultr.com/v2/inference
NETLIFY_SITE_ID=your_netlify_site_id
STRIPE_SECRET_KEY=sk_test_...
ELEVENLABS_API_KEY=your_elevenlabs_key
```

### 3. Run Demo Pipeline

```bash
./scripts/run_demo_seed.sh
```

This will:
1. Run 3 dream cycles for a seed concept
2. Crystallize top hallucination into blueprint
3. Deploy landing page to Netlify
4. Create Stripe test checkout
5. Generate ElevenLabs narration (optional)
6. Persist all artifacts to SmartMemory + SmartSQL

---

## Usage

### Python API

```python
from server.main import DreamforgeServer
import asyncio

async def main():
    server = DreamforgeServer()
    await server.initialize()

    result = await server.run_dream_pipeline(
        seed="nostalgic pocket biotech device",
        mood_vector={"nostalgic": 0.8, "biotech": 0.7, "playful": 0.5},
        constraint_vector={"price_max": 50, "form_factor": "pocket"},
        num_cycles=3
    )

    print(f"Deployed: {result['deployed_urls']['landing']}")
    print(f"Blueprint: {result['blueprint']['title']}")

asyncio.run(main())
```

### MCP Server

```bash
cd server
python main.py
```

Exposes MCP tools:
- `dream_cycle` — Run N dream cycles
- `crystallize` — Compile blueprint from candidates
- `manifest` — Deploy blueprint to live artifacts
- `query_experiments` — Retrieve past experiments

---

## Novel Technical Features

### Dream Perturbation Engine
- **Lévy Noise:** Heavy-tailed noise for radical jumps in latent space
- **Temporal Phase Shifts:** Oscillating perturbations create different concept "vibes" per cycle
- **Annealed Temperature:** High novelty early, refinement later

### Morphic Consolidator
- **Topological Clustering:** DBSCAN on embedding space to find stable motifs
- **Persistent Homology:** (Future) Track concept evolution across dream cycles

### Ritualized API Actions
- Treats deployment as "stochastic interventions" in the environment
- Randomized sequences of actions (tweet → deploy → email) for emergent virality

### Temporal Echo Replay
- (Future) Replay dream traces at different time dilations
- Fast consolidation = impulsive products
- Slow consolidation = refined products

---

## Safety & Ethics

- **Harmful Content Filter:** Vetos medical devices, weapons, drugs, illegal products
- **Test-Only Payments:** All Stripe checkouts in test mode — no real charges
- **Speculative Tagging:** All outputs tagged as "speculative / fictional"
- **Human Oversight:** User approval required before public deployment

---

## Demo (3 minutes)

See `demos/demo_script.md` for full walkthrough.

**Timeline:**
1. **0:00-0:40** — Seed input + 2 dream cycles (show hallucinations)
2. **0:40-1:10** — Crystallize top candidate into blueprint
3. **1:10-2:10** — Manifest: deploy landing page, Stripe checkout, voice narration
4. **2:10-2:30** — Show persistence: SmartSQL experiment row, memory traces
5. **2:30-3:00** — Idle, ready for next dream

---

## Roadmap

- [ ] **Phase 1:** Core pipeline (dream → crystallize → manifest) ✅
- [ ] **Phase 2:** Image generation integration (Vultr Stable Diffusion)
- [ ] **Phase 3:** Temporal echo replay (fast/slow consolidations)
- [ ] **Phase 4:** Multi-agent collaboration (dream siblings competing for resources)
- [ ] **Phase 5:** Market feedback loop (conversion data → prior evolution)

---

## KPIs

- **Dream Cycles → Prototypes:** N dreams → M viable blueprints
- **Time to Deploy:** Seed → live landing page (target: <2 minutes)
- **Novelty Score:** Embedding distance from seed corpus
- **Conversion Rate:** (Simulated) page views → checkouts
- **Memory Consolidation Index:** Prototype merges over time

---

## Contributing

This is a demo project for the Raindrop x Vultr hackathon. Contributions welcome after judging period.

---

## License

MIT License — see LICENSE file

---

## Credits

**Built by:** [Your Name]
**Hackathon:** Raindrop x Vultr Solopreneur Agent Challenge
**Technologies:** Raindrop MCP, Vultr Inference, ElevenLabs, Netlify, Stripe

---

## Contact

- GitHub: [@yourhandle](https://github.com/yourhandle)
- Demo Video: [Link]
- Live Demo: [Link]

---

**🌀 Dream → Crystallize → Manifest → Ship**

*The future of solopreneur creative production.*
