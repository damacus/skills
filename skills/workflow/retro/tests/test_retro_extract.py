import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from uuid import uuid4


EXTRACTOR = Path(__file__).resolve().parents[1] / "retro_extract.py"


class TranscriptScopeTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.store = Path(temporary.name) / "transcripts"
        self.project = Path(temporary.name) / "project"
        self.neighbour = self.project.with_name("project-other")

    def transcript_directory(self, project):
        return self.store / str(project).replace("/", "-")

    def write_session(self, project, slug, *, record_cwd=True):
        directory = self.transcript_directory(project)
        directory.mkdir(parents=True, exist_ok=True)
        session_id = str(uuid4())
        contents = {"type": "user", "slug": slug, "message": {"content": slug}}
        if record_cwd:
            contents["cwd"] = str(project)
        (directory / f"{session_id}.jsonl").write_text(json.dumps(contents) + "\n")
        return session_id

    def run_extractor(self, *args):
        return subprocess.run(
            [sys.executable, str(EXTRACTOR), str(self.project), *args],
            env={**os.environ, "AGENT_SESSION_PROJECTS_DIR": str(self.store)},
            capture_output=True,
            text=True,
            timeout=10,
        )

    def test_missing_project_does_not_fall_back(self):
        self.write_session(self.neighbour, "other project")

        recent = self.run_extractor()
        self.assertEqual(recent.returncode, 1, recent.stderr)
        self.assertEqual(recent.stdout, "")
        self.assertIn("No sessions found", recent.stderr)

        listing = self.run_extractor("--list")
        self.assertEqual(listing.returncode, 0, listing.stderr)
        self.assertEqual(listing.stdout.strip(), "No sessions found.")

    def test_similar_project_name_is_excluded_unless_requested(self):
        self.write_session(self.project, "current project")
        self.write_session(self.neighbour, "other project")

        recent = self.run_extractor("--last", "2")
        self.assertEqual(recent.returncode, 0, recent.stderr)
        self.assertIn("current project", recent.stdout)
        self.assertNotIn("other project", recent.stdout)

        for options in (("--list",), ("--last", "2")):
            with self.subTest(options=options):
                wider = self.run_extractor(*options, "--all-projects")
                self.assertEqual(wider.returncode, 0, wider.stderr)
                self.assertIn("current project", wider.stdout)
                self.assertIn("other project", wider.stdout)

    def test_uuid_lookup_uses_the_same_project_scope(self):
        own_id = self.write_session(self.project, "current project")
        other_id = self.write_session(self.neighbour, "other project")

        local = self.run_extractor("--session-id", own_id)
        self.assertEqual(local.returncode, 0, local.stderr)
        self.assertIn("current project", local.stdout)

        outside = self.run_extractor("--session-id", other_id)
        self.assertEqual(outside.returncode, 1, outside.stderr)
        self.assertEqual(outside.stdout, "")
        self.assertIn("not found", outside.stderr)

        wider = self.run_extractor("--session-id", other_id, "--all-projects")
        self.assertEqual(wider.returncode, 0, wider.stderr)
        self.assertIn("other project", wider.stdout)

    def test_colliding_directories_require_matching_recorded_workspace(self):
        colliding_project = self.project / "other"
        self.project = self.neighbour
        self.assertEqual(
            self.transcript_directory(colliding_project),
            self.transcript_directory(self.project),
        )
        self.write_session(self.project, "current project")
        collision_id = self.write_session(colliding_project, "colliding project")
        unknown_id = self.write_session(self.project, "unknown workspace", record_cwd=False)

        for options in (("--list",), ("--last", "3")):
            with self.subTest(options=options):
                result = self.run_extractor(*options)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("current project", result.stdout)
                self.assertNotIn("colliding project", result.stdout)
                self.assertNotIn("unknown workspace", result.stdout)

        for session_id in (collision_id, unknown_id):
            with self.subTest(session_id=session_id):
                scoped = self.run_extractor("--session-id", session_id)
                self.assertEqual(scoped.returncode, 1, scoped.stderr)
                self.assertEqual(scoped.stdout, "")
                wider = self.run_extractor("--session-id", session_id, "--all-projects")
                self.assertEqual(wider.returncode, 0, wider.stderr)
                self.assertIn(session_id, wider.stdout)

    def test_symlinks_cannot_expand_transcript_scope(self):
        other_id = self.write_session(self.neighbour, "other project")
        other_dir = self.transcript_directory(self.neighbour)
        own_dir = self.transcript_directory(self.project)
        own_dir.symlink_to(other_dir, target_is_directory=True)

        listing = self.run_extractor("--list")
        self.assertEqual(listing.stdout.strip(), "No sessions found.")

        own_dir.unlink()
        own_dir.mkdir()
        transcript = f"{other_id}.jsonl"
        (own_dir / transcript).symlink_to(other_dir / transcript)
        listing = self.run_extractor("--list")
        self.assertEqual(listing.stdout.strip(), "No sessions found.")
        outside = self.run_extractor("--session-id", other_id)
        self.assertEqual(outside.returncode, 1, outside.stderr)
        self.assertEqual(outside.stdout, "")

    def test_recent_session_count_accepts_one_to_five(self):
        for index in range(6):
            self.write_session(self.project, f"session {index}")

        for count in ("1", "5"):
            with self.subTest(count=count):
                valid = self.run_extractor("--last", count)
                self.assertEqual(valid.returncode, 0, valid.stderr)
                self.assertEqual(valid.stdout.count("# Session: "), int(count))

        for count in ("-1", "0", "6"):
            with self.subTest(count=count):
                invalid = self.run_extractor("--last", count)
                self.assertEqual(invalid.returncode, 2, invalid.stderr)
                self.assertEqual(invalid.stdout, "")
                self.assertIn("invalid choice", invalid.stderr)
