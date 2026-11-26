import tempfile
import unittest
from pathlib import Path

from app.ingest import chunk_text
from app.ingestion.markdown import build_embedding_text, load_markdown
from app.vector_store import VectorStore


class TestIngestion(unittest.TestCase):
    def test_chunk_text_does_not_emit_duplicate_tail_chunk(self):
        text = "A" * 700
        chunks = chunk_text(text, chunk_size=800, overlap=150)
        self.assertEqual(len(chunks), 1)
        self.assertEqual(chunks[0], text)

    def test_load_markdown_parent_sections_and_splitting(self):
        long_body = ("Sentence one explains architecture. " * 50).strip()
        md = (
            "# ReadyBuy\n\n"
            "## Architecture\n\n"
            "Layered controllers and services.\n\n"
            "### Deep Dive\n\n"
            f"{long_body}\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "projects" / "readybuy.md"
            path.parent.mkdir(parents=True)
            path.write_text(md, encoding="utf-8")

            chunks = load_markdown(str(path), project="ReadyBuy", max_chars=500, overlap=50)

        self.assertGreater(len(chunks), 2)
        self.assertEqual(chunks[0]["metadata"]["section"], "Architecture")
        self.assertEqual(chunks[0]["metadata"]["parent_section"], "ReadyBuy")
        self.assertEqual(chunks[1]["metadata"]["section"], "Deep Dive")
        self.assertEqual(chunks[1]["metadata"]["parent_section"], "Architecture")

        chunk_indices = [c["metadata"]["chunk_index"] for c in chunks]
        self.assertEqual(chunk_indices, list(range(len(chunks))))

        embedded = build_embedding_text(chunks[0])
        self.assertIn("Project: ReadyBuy", embedded)
        self.assertIn("Section: Architecture", embedded)

    def test_load_markdown_skips_pointer_stubs(self):
        md = (
            "# ReadyBuy\n\n"
            "## Overview\n\n"
            "ReadyBuy uses Redis and RabbitMQ.\n\n"
            "## Related Knowledge Documents\n\n"
            "For more information, retrieve:\n\n"
            "- `profile/about.md`\n"
            "- `profile/education.md`\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "projects" / "readybuy.md"
            path.parent.mkdir(parents=True)
            path.write_text(md, encoding="utf-8")

            chunks = load_markdown(str(path), project="ReadyBuy")

        self.assertEqual(len(chunks), 1)
        self.assertEqual(chunks[0]["metadata"]["section"], "Overview")

    def test_vector_store_point_id_is_deterministic_and_path_aware(self):
        id_a = VectorStore._generate_point_id(
            {"source": "about.md", "source_path": "about/about.md", "section": "Bio", "chunk_index": 0}
        )
        id_b = VectorStore._generate_point_id(
            {"source": "about.md", "source_path": "profile/about.md", "section": "Bio", "chunk_index": 0}
        )
        id_a_repeat = VectorStore._generate_point_id(
            {"source": "about.md", "source_path": "about/about.md", "section": "Bio", "chunk_index": 0}
        )
        self.assertEqual(id_a, id_a_repeat)
        self.assertNotEqual(id_a, id_b)


if __name__ == "__main__":
    unittest.main()
