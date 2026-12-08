"""A minimal coding agent: a language model in a loop with two tools.

Talks to any OpenAI-compatible chat-completions endpoint. Configure with:
    LLM_BASE_URL  e.g. https://openrouter.ai/api/v1
    LLM_API_KEY   your key
    LLM_MODEL     a model that supports tool calling
Run:  python mini_agent.py "How many lines are in README.md?"
"""
import json
import os
import subprocess
import sys
import urllib.request

TOOLS = [
    {"type": "function", "function": {
        "name": "read_file",
        "description": "Return the contents of a text file.",
        "parameters": {"type": "object",
                       "properties": {"path": {"type": "string"}},
                       "required": ["path"]}}},
    {"type": "function", "function": {
        "name": "run_shell",
        "description": "Run a shell command and return its output.",
        "parameters": {"type": "object",
                       "properties": {"command": {"type": "string"}},
                       "required": ["command"]}}},
]


def read_file(path):
    with open(path) as f:
        return f.read()


def run_shell(command):
    if input(f"\n  run `{command}`? [y/N] ").lower() != "y":
        return "The user refused to run this command."
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout + result.stderr


def call_model(messages):
    request = urllib.request.Request(
        os.environ["LLM_BASE_URL"].rstrip("/") + "/chat/completions",
        data=json.dumps({"model": os.environ["LLM_MODEL"],
                         "messages": messages, "tools": TOOLS}).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": "Bearer " + os.environ["LLM_API_KEY"]})
    with urllib.request.urlopen(request) as response:
        return json.load(response)


def main(task):
    messages = [
        {"role": "system", "content": "You are a helpful coding agent. "
         "Use the tools to inspect files and run commands; do not guess."},
        {"role": "user", "content": task},
    ]
    while True:
        reply = call_model(messages)
        message = reply["choices"][0]["message"]
        messages.append(message)
        print(f"\n[context: {reply['usage']['prompt_tokens']} tokens in, "
              f"{reply['usage']['completion_tokens']} out]")
        if not message.get("tool_calls"):
            print("\n" + message["content"])
            return
        for call in message["tool_calls"]:
            name = call["function"]["name"]
            args = json.loads(call["function"]["arguments"])
            print(f"  -> {name}({args})")
            output = {"read_file": read_file, "run_shell": run_shell}[name](**args)
            messages.append({"role": "tool", "tool_call_id": call["id"],
                             "content": output})


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]))
