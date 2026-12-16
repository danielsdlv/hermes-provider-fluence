"""Fluence Inference model provider for Hermes Agent."""

import json
import urllib.request

from providers import register_provider
from providers.base import ProviderProfile


class FluenceProfile(ProviderProfile):
    """OpenAI-compatible provider whose model picker lists only agent-capable models."""

    def fetch_models(self, *, api_key=None, base_url=None, timeout=8.0):
        """Return chat models that support tool calling.

        The Fluence model list is public, so no API key is sent with this request.
        """
        url = f"{(base_url or self.base_url).rstrip('/')}/models"
        request = urllib.request.Request(
            url,
            headers={"Accept": "application/json", "User-Agent": "hermes-provider-fluence/0.1.0"},
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                rows = json.load(response)["data"]
            models = [
                row["id"]
                for row in rows
                if row.get("tools") and "chat/completions" in row.get("protocols", ())
            ]
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            return None
        return models or None


register_provider(
    FluenceProfile(
        name="fluence",
        aliases=("fluence-inference",),
        display_name="Fluence Inference",
        description="Fluence Inference (OpenAI-compatible router)",
        signup_url="https://inference.fluence.cloud/app/keys",
        env_vars=("FLUENCE_API_KEY", "FLUENCE_BASE_URL"),
        base_url="https://api.fluence.cloud/v1",
        auth_type="api_key",
        api_mode="chat_completions",
        default_aux_model="deepseek/deepseek-v4.1-flash",
        fallback_models=(
            "deepseek/deepseek-v4.1-flash",
            "deepseek/deepseek-v4-pro-0813",
            "z-ai/glm-5.3-flashx",
            "openai/gpt-oss-120b",
            "qwen/qwen3-coder-next",
        ),
    )
)
