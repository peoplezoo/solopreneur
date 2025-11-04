"""
Manifestation Engine
Deploys blueprints to live outputs: landing page, Stripe, ElevenLabs voice, etc.
"""

import asyncio
import os
import subprocess
from typing import Dict, Any, Optional
import base64
import json
from pathlib import Path
import hashlib

# External service clients (stubs for now)
# import stripe
# from elevenlabs import generate, set_api_key


class Manifestor:
    """
    Deploys blueprints into live artifacts.
    """

    def __init__(self):
        self.template_dir = Path(__file__).parent.parent / "web" / "template"
        self.static_dir = Path(__file__).parent.parent / "web" / "static"

        # Service configs
        self.stripe_test_mode = True
        self.netlify_site_id = os.getenv("NETLIFY_SITE_ID", "")
        self.elevenlabs_api_key = os.getenv("ELEVENLABS_API_KEY", "")

    async def deploy_blueprint(self, blueprint: Dict[str, Any]) -> Dict[str, Any]:
        """
        Full manifestation pipeline.

        Args:
            blueprint: Blueprint dict from crystallizer

        Returns:
            Result dict with deployed URLs, trace_id, and artifacts
        """
        blueprint_id = blueprint["id"]
        print(f"[Manifestor] Deploying blueprint: {blueprint_id}")

        # Phase 1: Render landing page
        landing_path = await self._render_landing_page(blueprint)
        print(f"[Manifestor] Landing page rendered: {landing_path}")

        # Phase 2: Deploy to Netlify
        landing_url = await self._deploy_netlify(landing_path, blueprint_id)
        print(f"[Manifestor] Deployed to: {landing_url}")

        # Phase 3: Create Stripe checkout
        checkout_url = await self._create_stripe_checkout(blueprint)
        print(f"[Manifestor] Stripe checkout: {checkout_url}")

        # Phase 4: Generate voice narration (optional)
        audio_url = None
        if self.elevenlabs_api_key:
            audio_url = await self._generate_voice_narration(blueprint)
            print(f"[Manifestor] Voice narration: {audio_url}")

        # Generate manifest trace ID
        trace_id = hashlib.sha256(
            f"{blueprint_id}:{landing_url}".encode()
        ).hexdigest()[:16]

        return {
            "trace_id": trace_id,
            "blueprint_id": blueprint_id,
            "urls": {
                "landing": landing_url,
                "checkout": checkout_url,
                "audio": audio_url,
            },
            "artifacts": {
                "landing_path": str(landing_path),
            },
        }

    async def _render_landing_page(self, blueprint: Dict[str, Any]) -> Path:
        """
        Render landing page from Jinja template.

        Returns:
            Path to rendered HTML file
        """
        from jinja2 import Environment, FileSystemLoader

        # Setup Jinja
        env = Environment(loader=FileSystemLoader(str(self.template_dir)))
        template = env.get_template("landing.html")

        # Render
        html = template.render(
            title=blueprint["title"],
            tagline=blueprint["tagline"],
            description=blueprint["description"],
            key_feature=blueprint["key_feature"],
            price=blueprint["price"],
            hero_image=blueprint.get("hero_image_base64"),
            checkout_url="#",  # Placeholder, will be updated
        )

        # Write to static dir
        output_path = self.static_dir / f"{blueprint['id']}.html"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(html)

        return output_path

    async def _deploy_netlify(self, landing_path: Path, blueprint_id: str) -> str:
        """
        Deploy static site to Netlify.

        Returns:
            Deployed URL
        """
        # Check if Netlify CLI is available
        try:
            result = subprocess.run(
                ["netlify", "deploy", "--dir", str(landing_path.parent), "--prod"],
                capture_output=True,
                text=True,
                timeout=60
            )

            # Parse URL from output
            for line in result.stdout.split("\n"):
                if "Website URL:" in line or "Live URL:" in line:
                    url = line.split()[-1]
                    return url

            # Fallback
            return f"https://{self.netlify_site_id}.netlify.app"

        except (subprocess.TimeoutExpired, FileNotFoundError):
            # Netlify CLI not available or timed out
            # Return local file path as fallback
            return f"file://{landing_path.absolute()}"

    async def _create_stripe_checkout(self, blueprint: Dict[str, Any]) -> str:
        """
        Create Stripe checkout session (test mode).

        Returns:
            Checkout URL
        """
        # TODO: Implement real Stripe integration
        # stripe.api_key = os.getenv("STRIPE_SECRET_KEY", "sk_test_...")

        # For now, return test URL
        checkout_url = f"https://checkout.stripe.com/test/{blueprint['id']}"

        print(f"[Manifestor] Stripe test checkout: {checkout_url}")
        print(f"[Manifestor] Amount: ${blueprint['price']} (test mode)")

        return checkout_url

    async def _generate_voice_narration(self, blueprint: Dict[str, Any]) -> Optional[str]:
        """
        Generate ElevenLabs voice narration for dream log.

        Returns:
            URL to audio file
        """
        # TODO: Implement ElevenLabs integration
        # set_api_key(self.elevenlabs_api_key)

        # Narration script
        script = f"""
        {blueprint['title']}.
        {blueprint['tagline']}.
        {blueprint['description']}.
        Key feature: {blueprint['key_feature']}.
        Available now for ${blueprint['price']}.
        """.strip()

        print(f"[Manifestor] Voice narration script: {len(script)} chars")

        # For now, return placeholder
        return None
