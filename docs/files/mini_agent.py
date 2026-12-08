"""A minimal coding agent: a language model in a loop with two tools.

Talks to the Anthropic Messages API with the standard library only.
Needs ANTHROPIC_API_KEY in the environment.
Run:  python mini_agent.py "How many lines are in README.md?"
"""
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

MODEL = "claude-haiku-5-5"
URL = os.environ.get("ANTHROPIC_BASE_URL", "https://api.anthropic.com") + "/v1/messages"
SYSTEM = ("You are a coding agent working in the current folder. "
          "Use the tools to inspect files and run commands; do not guess.")
TOOLS = [
    {"name": "read_file",
     "description": "Return the contents of a text file.",
     "input_schema": {"type": "object",
                      "properties": {"path": {"type": "string"}},
                      "required": ["path"]}},
    {"name": "run_shell",
     "description": "Run a shell command in the current folder and return its output.",
     "input_schema": {"type": "object",
                      "properties": {"command": {"type": "string"}},
                      "required": ["command"]}},
]


def read_file(path):
    with open(path) as f:
        return f.read()


def run_shell(command):
    if input(f"  run `{command}`? [y/N] ").strip().lower() != "y":
        return "The user refused to run this command."
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout + result.stderr


def call_model(messages):
    body = {"model": MODEL, "max_tokens": 16000, "system": SYSTEM,
            "tools": TOOLS, "messages": messages}
    request = urllib.request.Request(
        URL, data=json.dumps(body).encode(),
        headers={"x-api-key": os.environ["ANTHROPIC_API_KEY"],
                 "anthropic-version": "2023-06-01",
                 "content-type": "application/json"})
    try:
        with urllib.request.urlopen(request) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        sys.exit(f"API error {error.code}: {error.read().decode()}")


def main(task):
    messages = [{"role": "user", "content": task}]
    calls = 0
    while True:
        reply = call_model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        calls += 1
        usage = reply["usage"]
        print(f"[call {calls}: {usage['input_tokens']} tokens in, "
              f"{usage['output_tokens']} out]")
        if reply["stop_reason"] != "tool_use":
            for block in reply["content"]:
                if block["type"] == "text":
                    print("\n" + block["text"])
            return
        results = []
        for block in reply["content"]:
            if block["type"] != "tool_use":
                continue
            print(f"  -> {block['name']}({block['input']})")
            tool = {"read_file": read_file, "run_shell": run_shell}[block["name"]]
            result = {"type": "tool_result", "tool_use_id": block["id"]}
            try:
                result["content"] = tool(**block["input"])
            except Exception as error:  # tell the model, so it can try something else
                result.update(content=str(error), is_error=True)
            results.append(result)
        messages.append({"role": "user", "content": results})


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]))
