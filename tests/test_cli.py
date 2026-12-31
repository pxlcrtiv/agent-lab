"""CLI regression tests.

Guards the documented ``--state k=v k=v k=v`` syntax (one flag, many pairs)
used by the CI smoke step and the demo script, plus the legacy repeated-flag
form. See ci.yml step "Smoke-test the lead-triage workflow".

Also guards critic flag plumbing: ``--max-revisions`` must reach whichever
critic the backend selection picks (mock included).
"""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from agentlab.agent import Agent
from agentlab.builtin_tools import default_tool_registry
from agentlab.cli import main
from agentlab.llm import MockBackend
from agentlab.memory import Memory

LEAD_TRIAGE = "examples/lead_triage.py"


class CliStateParsingTests(unittest.TestCase):
    def test_multiple_pairs_after_single_flag(self):
        """The documented + CI form: --state k1=v1 k2=v2 ..."""
        rc = main(["workflow", LEAD_TRIAGE, "--state",
                   "role_type=ai-agent-engineer", "remote=true", "visa=true"])
        self.assertEqual(rc, 0)

    def test_single_pair(self):
        rc = main(["workflow", LEAD_TRIAGE, "--state", "role_type=x"])
        self.assertEqual(rc, 0)

    def test_repeated_flags_still_accepted(self):
        rc = main(["workflow", LEAD_TRIAGE,
                   "--state", "role_type=x", "--state", "remote=true"])
        self.assertEqual(rc, 0)

    def test_malformed_pair_exits_with_usage_error(self):
        with self.assertRaises(SystemExit):
            main(["workflow", LEAD_TRIAGE, "--state", "noequals"])


class CliRunTests(unittest.TestCase):
    def test_run_critic_consumes_agent_evidence(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            memory = Memory(tmp / "memory.jsonl")
            backend = MockBackend()
            agent = Agent(backend, default_tool_registry(memory, tmp / "todo.json"))
            output = io.StringIO()
            with patch("agentlab.cli._build_agent", return_value=(agent, backend)):
                with contextlib.redirect_stdout(output):
                    rc = main(["run", "Calculate 2 + 2", "--critic"])
            self.assertEqual(rc, 0)
            self.assertIn("critic:", output.getvalue())
            self.assertIn("verdict=pass", output.getvalue())

    def test_max_revisions_reaches_mock_critic(self):
        """--max-revisions must cap the mock critic too, not just the LLM one.

        With ``max_turns=1`` the run stops on the turn budget, so the mock
        critic wants to revise: at the cap of 0 the verdict must stay
        ``revise``; the default cap would revise once and pass.
        """
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            memory = Memory(tmp / "memory.jsonl")
            backend = MockBackend()
            agent = Agent(
                backend, default_tool_registry(memory, tmp / "todo.json"), max_turns=1
            )
            output = io.StringIO()
            with patch("agentlab.cli._build_agent", return_value=(agent, backend)):
                with contextlib.redirect_stdout(output):
                    rc = main(["run", "Calculate 2 + 2", "--critic", "--max-revisions", "0"])
            self.assertEqual(rc, 0)
            summary = next(
                line for line in output.getvalue().splitlines() if line.startswith("critic:")
            )
            self.assertIn("verdict=revise", summary)  # cap held: never revised to a pass


if __name__ == "__main__":
    unittest.main()
