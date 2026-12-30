"""The one place where these programs call an AI model. Every call costs money or counts against a plan.

A model whose name starts with gpt- is called through OpenAI's Responses API, with the key taken from the environment variable
OPENAI_API_KEY. Any other name is passed to Claude Code, whose command, claude, must be installed and signed in. The model gets the
instructions and the message and nothing else: no tools, no connectors, and an empty folder to work in.
"""
import json
import os
import subprocess
import tempfile
import urllib.error
import urllib.request


def ask(model, effort, instructions, message, timeout=1800):
    """Send one request and return the text of the reply."""
    if model.startswith("gpt-"):
        body = json.dumps({"model": model, "instructions": instructions, "input": message, "reasoning": {"effort": effort}, "store": False}).encode()
        request = urllib.request.Request("https://api.openai.com/v1/responses", data=body, method="POST",
                                         headers={"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"], "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as f:
                d = json.load(f)
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"the request failed with HTTP {e.code}") from None
        if d.get("status") != "completed":
            raise RuntimeError(f"the reply came back {d.get('status')}")
        return "".join(c.get("text", "") for item in d["output"] if item.get("type") == "message" for c in item["content"] if c.get("type") == "output_text")
    with tempfile.TemporaryDirectory() as empty:
        p = subprocess.run(["claude", "-p", "--model", model, "--effort", effort, "--tools", "", "--strict-mcp-config", "--system-prompt", instructions, "--output-format", "json"],
                           input=message, capture_output=True, text=True, cwd=empty, timeout=timeout)
    if p.returncode:
        raise RuntimeError("claude ended with an error: " + (p.stderr or p.stdout)[-300:])
    return json.loads(p.stdout)["result"]
