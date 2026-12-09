"""Talking to Claude: one helper for every Studio step, with cost tracking.

Credentials: `ant auth login` (browser sign-in to a Claude Console account), or ANTHROPIC_API_KEY in publisher/.env.
"""
import json
import os
import re

from .. import config

# Approximate prices (USD) for the cost shown in the Studio; check the Claude pricing page for current numbers.
PRICE_IN, PRICE_OUT, PRICE_SEARCH = 4 / 1e6, 20 / 1e6, 10 / 1000
FALLBACK_BETA = "server-side-fallback-2026-07-01"


class StudioError(Exception):
    pass


_client = None


def client():
    global _client
    if _client is None:
        try:
            import anthropic
        except ImportError:
            raise StudioError("The Claude library is missing. Close the app and double-click start-publisher.bat again.")
        if not os.environ.get("ANTHROPIC_API_KEY", "").strip():
            os.environ.pop("ANTHROPIC_API_KEY", None)  # an empty line in .env must not hide an `ant auth login` sign-in
        try:
            _client = anthropic.Anthropic(max_retries=4)
        except Exception as e:
            raise StudioError("No Claude sign-in found. Put your key in publisher\\.env after ANTHROPIC_API_KEY= "
                              f"(or run `ant auth login`), then restart the app. ({e})")
    return _client


class Meter:
    """Adds up tokens and web searches across calls, for the cost shown to the user."""

    def __init__(self, data=None):
        self.data = data if data is not None else {"input": 0, "output": 0, "searches": 0}

    def add(self, msg):
        u = msg.usage
        self.data["input"] += (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) \
            + (getattr(u, "cache_read_input_tokens", 0) or 0)
        self.data["output"] += u.output_tokens or 0
        stu = getattr(u, "server_tool_use", None)
        if stu is not None:
            self.data["searches"] += getattr(stu, "web_search_requests", 0) or 0

    @property
    def dollars(self):
        d = self.data
        return round(d["input"] * PRICE_IN + d["output"] * PRICE_OUT + d["searches"] * PRICE_SEARCH, 2)


def _explain(e):
    import anthropic
    if isinstance(e, anthropic.AuthenticationError):
        return "Claude did not accept the key. Check ANTHROPIC_API_KEY in publisher\\.env (or run `ant auth login`), then restart."
    if isinstance(e, anthropic.PermissionDeniedError):
        return f"Your Claude account can't use this ({e.message}). Check your Console plan and credit balance."
    if isinstance(e, anthropic.RateLimitError):
        return "Claude is busy or your account hit its rate limit. Wait a minute and press Try again."
    if isinstance(e, anthropic.BadRequestError) and "credit" in str(e.message).lower():
        return "Your Claude account is out of credit. Add credit at console.anthropic.com > Billing."
    if isinstance(e, anthropic.APIConnectionError):
        return "Could not reach Claude. Check your internet connection."
    if isinstance(e, anthropic.APIStatusError):
        return f"Claude returned an error ({e.status_code}): {e.message}"
    return str(e)


def call(system, prompt, *, meter, tools=None, schema=None, max_tokens=32000, effort=None, collect=None):
    """One Claude request (streamed, so long answers don't time out). Returns the final message.
    Long web-search turns can pause; they are resumed automatically."""
    import anthropic
    messages = [{"role": "user", "content": prompt}]
    kw = {"model": config.STUDIO_MODEL, "max_tokens": max_tokens, "system": system,
          "thinking": {"type": "adaptive"}, "output_config": {"effort": effort or config.STUDIO_EFFORT}}
    if schema:
        kw["output_config"]["format"] = {"type": "json_schema", "schema": schema}
    if tools:
        kw["tools"] = tools
    for _ in range(10):
        try:
            # fallbacks="default": if the model declines on policy grounds, the API retries on a recommended model
            with client().beta.messages.stream(betas=[FALLBACK_BETA], messages=messages,
                                               extra_body={"fallbacks": "default"}, **kw) as stream:
                msg = stream.get_final_message()
        except anthropic.APIError as e:
            raise StudioError(_explain(e)) from e
        meter.add(msg)
        if collect is not None:
            collect.append(msg)
        if msg.stop_reason == "refusal":
            d = getattr(msg, "stop_details", None)
            raise StudioError("Claude declined this request" + (f": {d.explanation}" if d and getattr(d, "explanation", None) else ".")
                              + " Try rewording the topic or direction.")
        if msg.stop_reason == "pause_turn":
            messages = messages + [{"role": "assistant", "content": msg.content}]
            continue
        if msg.stop_reason == "max_tokens":
            raise StudioError("Claude's answer was cut off (too long). Try a shorter duration, then Try again.")
        return msg
    raise StudioError("Claude's web research did not finish. Press Try again.")


def text_of(msg):
    return "".join(b.text for b in msg.content if b.type == "text").strip()


def json_of(msg):
    t = text_of(msg)
    try:
        return json.loads(t)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", t, re.S)
        if m:
            return json.loads(m.group(0))
        raise StudioError("Claude's answer was not in the expected format. Press Try again.")


def sources_seen(msg_list):
    """Every web page Claude actually searched or opened, as {url: title}."""
    seen = {}
    for msg in msg_list:
        for b in msg.content:
            d = b.to_dict() if hasattr(b, "to_dict") else dict(b)
            if d.get("type") == "web_search_tool_result" and isinstance(d.get("content"), list):
                for r in d["content"]:
                    if r.get("url"):
                        seen[r["url"]] = r.get("title", "")
            elif d.get("type") == "web_fetch_tool_result":
                c = d.get("content") or {}
                if c.get("url"):
                    seen[c["url"]] = (c.get("content") or {}).get("title", "") if isinstance(c.get("content"), dict) else ""
            elif d.get("type") == "text":
                for cit in d.get("citations") or []:
                    if cit.get("url"):
                        seen.setdefault(cit["url"], cit.get("title", ""))
    return seen
