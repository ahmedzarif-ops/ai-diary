"""Made-up Claude Code logs. Nothing here comes from a real session."""
import json
import os
import time
from datetime import datetime, timezone

HOUR = 3600.0
NO_MATCH = "(eval):1: no matches found: "


class Logs:
    def __init__(self, home, now=None):
        self.home, self.now, self.n = str(home), now or time.time(), 0
        self.projects = os.path.join(self.home, "projects")
        os.makedirs(self.projects, exist_ok=True)

    def uid(self, kind="u"):
        self.n += 1
        return "%s_%06d" % (kind, self.n)

    def chat(self, project="notes-app", hours_ago=30.0, parent=None):
        return Chat(self, project, self.now - hours_ago * HOUR, parent)


class Chat:
    def __init__(self, logs, project, start, parent):
        self.logs, self.clock, self.helper = logs, start, bool(parent)
        self.cwd = "/work/" + project
        self.id = logs.uid("agent" if parent else "chat")
        folder = os.path.join(logs.projects, self.cwd.replace("/", "-"))
        if parent:
            folder = os.path.join(folder, parent.id, "subagents")
        os.makedirs(folder, exist_ok=True)
        self.path = os.path.join(folder, self.id + ".jsonl")

    def add(self, kind, step=20.0, **fields):
        self.clock += step
        when = datetime.fromtimestamp(self.clock, timezone.utc).isoformat().replace("+00:00", "Z")
        record = {"type": kind, "uuid": self.logs.uid(), "timestamp": when, "cwd": self.cwd,
                  "sessionId": self.id, "isSidechain": self.helper}
        record.update(fields)
        self.raw(json.dumps(record))
        return record

    def raw(self, *lines):
        with open(self.path, "a", encoding="utf-8") as handle:
            handle.writelines(line + "\n" for line in lines)

    def ask(self, text, step=60.0, **fields):
        return self.add("user", step, message={"role": "user", "content": text}, **fields)

    def say(self, text):
        return self.add("assistant", message={"id": self.logs.uid("msg"), "role": "assistant",
                                              "content": [{"type": "text", "text": text}]})

    def call(self, tool, tool_input, result="", error=False, took=1.0, copies=1, **block):
        """One step: Claude calls a tool, and the answer comes back `took` seconds later."""
        call = self.logs.uid("toolu")
        for _ in range(copies):
            self.add("assistant", 5.0 / copies, message={"id": self.logs.uid("msg"), "role": "assistant", "content": [
                {"type": "tool_use", "id": call, "name": tool, "input": tool_input}]})
        block = dict({"type": "tool_result", "tool_use_id": call, "content": result, "is_error": error}, **block)
        self.add("user", took, message={"role": "user", "content": [block]})
        return call

    def run(self, command, result="", error=False, **more):
        return self.call("Bash", {"command": command}, ("Exit code 1\n" if error else "") + result, error, **more)

    def work(self, steps):
        """Ordinary work that is fine."""
        for _ in range(steps):
            self.call("Edit", {"file_path": self.cwd + "/SECRET-FILE.py", "new_string": self.logs.uid()}, "Updated.")


def healthy(logs, chats=4):
    for c in range(chats):
        chat = logs.chat("recipe-site", hours_ago=20 + 9 * c)
        chat.ask("SECRET-PROMPT add a page")
        chat.run("ls -la", "index.html\nabout.html")
        chat.run("npm test", "12 passed")
        chat.work(6)


def example(logs):
    """The sample for the reel: small numbers, all made up."""
    healthy(logs, 12)
    for c in range(21):
        chat = logs.chat("notes-app", hours_ago=12 + 11 * c)
        chat.ask("SECRET-PROMPT find the old notes")
        for i in range(2 + (c % 3 == 0)):
            chat.run("grep -rn 'SECRET words %d' --include=*.md . | head -20" % i, NO_MATCH + "--include=*.md")
        chat.work(8)
        if c < 9:
            for i in range(3):
                chat.run("sleep %d; tail -2 build.log" % (90 + i), "still building %d" % i, took=91)
        if c % 2:
            chat.call("Read", {"file_path": "/work/SECRET/plan-%d.png" % c}, "File does not exist. Note: your current "
                      "working directory is /work/notes-app.", True)
        if c < 13:
            chat.run("python3 cards.py", 'Traceback (most recent call last):\n  File "/work/SECRET/cards.py", '
                     "line 1, in <module>\nModuleNotFoundError: No module named 'PIL'", True)
        if c % 4 == 0:
            chat.call("Edit", {"file_path": "/work/x.py"}, "<tool_use_error>File has not been read yet. "
                      "Read it first before writing to it.</tool_use_error>", True)


if __name__ == "__main__":
    import sys
    example(Logs(sys.argv[1]))
