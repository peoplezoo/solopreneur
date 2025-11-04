# Chronosynaptic Dreamforge — Demo Script (3 minutes)

## Overview
A live demonstration of autonomous product invention: from dream cycles to deployed landing page in under 3 minutes.

---

## Timeline

### 0:00-0:05 — Title Slate (5s)
**VISUAL:** Dreamforge logo with glitch effect
**NARRATION:** "Chronosynaptic Dreamforge — A Dream, Built, Shipped"

---

### 0:05-0:40 — Seed & Dream Cycles (35s)

**ACTION:**
```bash
./scripts/run_demo_seed.sh
```

**INPUT SHOWN:**
```json
{
  "seed": "nostalgic pocket biotech device",
  "mood": {
    "nostalgic": 0.8,
    "biotech": 0.7,
    "playful": 0.5
  },
  "constraints": {
    "price_max": 50,
    "form_factor": "pocket",
    "target_market": "solopreneur"
  }
}
```

**VISUAL:**
- Terminal showing dream cycle execution
- Split screen: left = code output, right = generated hallucinations
- Show 2 accelerated dream cycles:
  - Cycle 1: temperature=1.0, high novelty
  - Cycle 2: temperature=0.5, refined

**OUTPUT SHOWN:**
```
[Dreamer] Cycle 1/3 (temp=1.000, phase=0.000)
  → Generated: MemoryMoth™ - Neural Pattern Collector
  → Novelty: 0.87

[Dreamer] Cycle 2/3 (temp=0.707, phase=0.333)
  → Generated: BioCharm Nexus - DNA Memory Capsule
  → Novelty: 0.64

[Dreamer] Generated 3 candidates
```

**NARRATION:** "Feed the dream seed. Watch as controlled chaos produces radical concepts. Each cycle perturbs memory vectors, exploring latent space."

---

### 0:40-1:10 — Crystallize (30s)

**ACTION:**
Crystallizer selects top candidate and compiles blueprint

**VISUAL:**
- Show clustering visualization (optional: 3D embedding space)
- Highlight selected candidate
- Display blueprint generation in real-time

**OUTPUT SHOWN:**
```
[Crystallizer] Compiling blueprint from 3 candidates
[Consolidator] Found 2 clusters
[Crystallizer] Selected: BioCharm Nexus
  Title: BioCharm Nexus
  Tagline: Your DNA, Your Story
  Price: $39
  Novelty: 0.64
```

**Blueprint JSON preview:**
```json
{
  "id": "bp_7f3a9e2c1b8d",
  "title": "BioCharm Nexus",
  "tagline": "Your DNA, Your Story",
  "description": "A pocket-sized biotech marvel that captures your genetic signature as a wearable charm...",
  "price": 39,
  "deploy_script": "..."
}
```

**NARRATION:** "The morphic consolidator finds stable patterns. One concept crystallizes into an executable blueprint."

---

### 1:10-2:10 — Manifest (60s)

**ACTION:**
Deploy pipeline executes

**VISUAL:**
- Show parallel execution:
  1. Landing page render
  2. Netlify deploy
  3. Stripe checkout creation
  4. (Optional) ElevenLabs voice generation

**OUTPUT SHOWN:**
```
[Manifestor] Deploying blueprint: bp_7f3a9e2c1b8d
[Manifestor] Landing page rendered: web/static/bp_7f3a9e2c1b8d.html
[Manifestor] Deployed to: https://biocharm-nexus.netlify.app
[Manifestor] Stripe checkout: https://checkout.stripe.com/test/bp_7f3a9e2c1b8d
[Manifestor] Voice narration: https://audio.dreamforge.ai/bp_7f3a9e2c1b8d.mp3
```

**VISUAL:**
- Switch to browser
- Show live landing page loading
- Scroll through product page
- Click "Get It Now" → Stripe test checkout appears
- Play 10s of ElevenLabs narration (voice reading product description)

**NARRATION:** "From hallucination to reality. A live landing page, payment flow, and voice narration — all autonomous."

---

### 2:10-2:30 — Result & Memory (20s)

**ACTION:**
Show persistence layer

**OUTPUT SHOWN:**
```
[DB] Inserted experiment: exp_3c7d9f2a
[Memory] Stored dream: dream_7f3a9e2c
[Memory] Stored blueprint: blueprint_7f3a9e2c
[Memory] Updated priors with feedback

Experiment Summary:
  Seed: nostalgic pocket biotech device
  Dreams: 3
  Novelty: 0.64
  Deployed: https://biocharm-nexus.netlify.app
  Memory trace: trace_7f3a9e2c1b8d
```

**VISUAL:**
- Quick glimpse of SmartSQL database with experiment row
- Show conversion tracking placeholder (impressions: 0, conversions: 0)
- Show memory bucket with stored artifacts

**NARRATION:** "Every artifact persists. The agent learns from outcomes, evolving its creative priors."

---

### 2:30-2:40 — Close (10s)

**OUTPUT SHOWN:**
```
[Dreamforge] Dream cycle complete.
[Dreamforge] Next dream queued...
```

**VISUAL:**
- Return to terminal
- Show idle cursor blinking, ready for next seed

**NARRATION:** "One dream cycle. Many more waiting. The Chronosynaptic Dreamforge — inventing, building, shipping, autonomously."

---

## Post-Demo: Q&A Talking Points

1. **Weirdness Factor:** Not just text generation — tangible artifacts (landing page, checkout, voice)
2. **Technical Novelty:** Dream perturbation engine, topological clustering, ritualized actions
3. **Raindrop Integration:** SmartMemory for dream traces, SmartSQL for experiments, SmartInference for embeddings
4. **Vultr GPU:** Heavy lifting for multimodal generation (text + image embeddings)
5. **Solopreneur Value:** One operator gets continuous creative + execution pipeline
6. **Safety:** Harmful content filter, test-only checkouts, speculative product tagging

---

## Setup Requirements

- Python 3.10+
- Vultr API key (inference endpoint)
- Raindrop MCP server
- Netlify CLI (optional, for live deploy)
- Stripe test keys (optional)
- ElevenLabs API key (optional)

---

## Fallback Plan (if live demo fails)

- Have pre-recorded screen capture ready
- Show static screenshots of key stages
- Walk through code and explain architecture
