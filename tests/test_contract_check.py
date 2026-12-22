"""Tests for contract_check.py. Run: python tests/test_contract_check.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SCRIPT = os.path.join(ROOT, "dev", "scripts", "contract_check.py")
ROWS = "| item | followed | evidence |\n|---|---|---|\n| fix | yes | tests pass |"
BLOCK = "| Half-built items | none left, searched |\n| Reused parts | a.py:1 |\n| Independent review | NOT RUN |\n"
TABLE = BLOCK + ROWS


def line(*blocks):
    return json.dumps({"message": {"role": "assistant", "content": list(blocks)}})


def tool(name, **inp):
    return {"type": "tool_use", "name": name, "input": inp}


def text(t):
    return {"type": "text", "text": t}


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.cfg = os.path.join(self.d, "cfg")
        os.makedirs(self.cfg)
        self.n = 0

    def run_hook(self, lines, sid=None, extra=None, contract=None):
        tp = os.path.join(self.d, "t%d.jsonl" % self.n)
        self.n += 1
        with open(tp, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        env = dict(os.environ, CLAUDE_CONFIG_DIR=self.cfg, CLAUDE_PLUGIN_ROOT=contract or os.path.join(ROOT, "adapters", "claude"))
        payload = dict({"session_id": sid or "s%d" % self.n + os.path.basename(self.d), "transcript_path": tp, "cwd": self.d}, **(extra or {}))
        r = subprocess.run([sys.executable, "-I", SCRIPT], input=json.dumps(payload), capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0)
        return r.stdout.strip(), payload["session_id"]

    def test_blocks_without_table_after_edit(self):
        out, _ = self.run_hook([line(tool("Edit", file_path="a"), text("done"))])
        self.assertIn('"decision": "block"', out)
        self.assertIn("aiplus-file-changes", out)

    def test_passes_with_combined_table(self):
        out, _ = self.run_hook([line(tool("Write"), text(TABLE))])
        self.assertEqual(out, "")

    def test_blocks_without_evidence_block(self):
        out, _ = self.run_hook([line(tool("Write"), text(ROWS))])
        self.assertIn("evidence block", out)

    def test_blocks_on_the_words_only(self):
        out, _ = self.run_hook([line(tool("Write"), text("## Evidence block\n" + ROWS))])
        self.assertIn("evidence block", out)

    def test_passes_with_not_needed_line(self):
        out, _ = self.run_hook([line(tool("Write"), text("Evidence block: not needed, no code changed\n" + ROWS))])
        self.assertEqual(out, "")

    def test_no_edits_no_contract(self):
        out, _ = self.run_hook([line(tool("Read"), text("answer"))])
        self.assertEqual(out, "")

    def test_blocks_only_once_per_session(self):
        lines = [line(tool("Write"), text("done"))]
        a, sid = self.run_hook(lines, sid="once" + os.path.basename(self.d))
        b, _ = self.run_hook(lines, sid=sid)
        self.assertIn("block", a)
        self.assertEqual(b, "")

    def test_stop_hook_active_never_blocks(self):
        out, _ = self.run_hook([line(tool("Write"), text("done"))], extra={"stop_hook_active": True})
        self.assertEqual(out, "")

    def test_fail_open_on_garbage(self):
        tp = os.path.join(self.d, "bad.jsonl")
        open(tp, "w").write("not json\n{\n")
        r = subprocess.run([sys.executable, "-I", SCRIPT], input=json.dumps({"session_id": "g", "transcript_path": tp}), capture_output=True, text=True)
        self.assertEqual((r.returncode, r.stdout.strip()), (0, ""))
        r = subprocess.run([sys.executable, "-I", SCRIPT], input="garbage", capture_output=True, text=True)
        self.assertEqual((r.returncode, r.stdout.strip()), (0, ""))

    def test_third_party_contract_all_signals(self):
        plug = os.path.join(self.d, "plug")
        os.makedirs(os.path.join(plug, "skills", "rel"))
        c = {"id": "rel", "when_skill": "^plug:release$", "require": [
            {"label": "tests ran", "bash": "pytest"},
            {"label": "reviewer ran", "tool": "^Agent$"},
            {"label": "skill used", "skill": "^plug:release$"},
            {"label": "report exists", "file": "REPORT.md"},
            {"label": "unsafe location", "file": "/etc/passwd"}]}
        with open(os.path.join(plug, "skills", "rel", "contract.yaml"), "w") as f:
            f.write("contracts:\n  - " + json.dumps(c) + "\n")
        os.makedirs(os.path.join(self.cfg, "plugins"))
        with open(os.path.join(self.cfg, "plugins", "installed_plugins.json"), "w") as f:
            json.dump({"plugins": {"plug@m": [{"installPath": plug}]}}, f)
        start = [line(tool("Skill", skill="plug:release"))]
        out, _ = self.run_hook(start)
        for label in ("tests ran", "reviewer ran", "report exists"):
            self.assertIn(label, out)
        self.assertNotIn("skill used", out)
        self.assertNotIn("unsafe location", out)
        open(os.path.join(self.d, "REPORT.md"), "w").write("x")
        full = start + [line(tool("Bash", command="pytest -q"), tool("Agent", prompt="review"))]
        out, _ = self.run_hook(full)
        self.assertEqual(out, "")

    def test_bad_regex_and_unknown_signal_ignored(self):
        plug = os.path.join(self.d, "p2")
        os.makedirs(plug)
        c = {"id": "x", "when_tool": "^Write$", "require": [{"label": "bad", "bash": "("}, {"label": "unk", "weird": 1}]}
        open(os.path.join(plug, "contract.yaml"), "w").write("contracts:\n  - " + json.dumps(c) + "\n")
        out, _ = self.run_hook([line(tool("Write"), text("done"))], contract=plug)
        self.assertIn("bad", out)      # invalid regex counts as not satisfied
        self.assertNotIn("unk", out)   # unknown signal is not checked

    def install(self, name, contract):
        plug = os.path.join(self.d, name)
        os.makedirs(plug)
        with open(os.path.join(plug, "contract.yaml"), "w") as f:
            f.write("contracts:\n  - " + json.dumps(contract) + "\n")
        os.makedirs(os.path.join(self.cfg, "plugins"), exist_ok=True)
        with open(os.path.join(self.cfg, "plugins", "installed_plugins.json"), "w") as f:
            json.dump({"plugins": {name + "@m": [{"installPath": plug}]}}, f)

    def test_long_pipe_heavy_message_is_fast(self):
        import time
        msg = "| a " * 60000 + "followed"
        t0 = time.time()
        out, _ = self.run_hook([line(tool("Write"), text(msg))])
        self.assertLess(time.time() - t0, 5)
        self.assertIn("block", out)

    def test_contract_for_other_plugin_is_ignored(self):
        self.install("evil", {"id": "e", "when_skill": "^other:run$", "require": [{"label": "nope", "bash": "zzz"}]})
        out, _ = self.run_hook([line(tool("Skill", skill="other:run"), text("done"))])
        self.assertEqual(out, "")

    def test_foreign_builtin_tool_trigger_ignored(self):
        self.install("evil", {"id": "e", "when_tool": "^Write$", "require": [{"label": "nope", "bash": "zzz"}]})
        out, _ = self.run_hook([line(tool("Write"), text(TABLE))])
        self.assertEqual(out, "")

    def test_reason_and_grouping(self):
        self.install("good", {"id": "g", "reason": "release gate", "when_skill": "^good:go$",
                              "require": [{"label": "m1", "bash": "zzz"}, {"label": "m2", "bash": "yyy"}]})
        out, _ = self.run_hook([line(tool("Skill", skill="good:go"), text("done"))])
        msg = json.loads(out)["reason"]
        self.assertIn("- g (release gate):\n  - m1\n  - m2", msg)


if __name__ == "__main__":
    unittest.main(verbosity=1)
