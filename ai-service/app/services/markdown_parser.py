import re
from pathlib import Path
from typing import Any, Union


OWNER = "Anurag Kumar"


def clean_text(text: str) -> str:
    """
    Normalise whitespace without destroying Markdown list structure.
    """
    text = text.strip()

    # Remove excessive blank lines.
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text


def infer_document_type(file_path: Path) -> str:
    """
    Infer document type from the knowledge-base folder.
    """
    parts = [part.lower() for part in file_path.parts]

    if "projects" in parts:
        return "project"

    if "profile" in parts:
        return "profile"

    if "resume" in parts:
        return "resume"

    return "knowledge"


def parse_markdown_sections(file_path: Union[str, Path]) -> list[dict[str, Any]]:
    """
    Parse a Markdown document into heading-aware sections.

    Example:

        # ReadyBuy

        ## Architecture
        ...

        ## RabbitMQ
        ...

    becomes separate section objects carrying document and heading metadata.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Markdown file not found: {path}")

    text = path.read_text(encoding="utf-8")

    document_type = infer_document_type(path)

    sections = []

    document_title = path.stem
    current_h1 = None
    current_h2 = None
    current_h3 = None
    content_buffer = []

    def save_section():
        nonlocal content_buffer

        content = clean_text("\n".join(content_buffer))

        if not content:
            content_buffer = []
            return

        section_name = current_h3 or current_h2 or current_h1 or document_title

        metadata = {
            "source": path.name,
            "document_type": document_type,
            "section": section_name,
            "owner": OWNER,
        }

        if current_h1:
            metadata["document_title"] = current_h1
        else:
            metadata["document_title"] = document_title

        if current_h2:
            metadata["parent_section"] = current_h2

        if document_type == "project":
            metadata["project"] = current_h1 or document_title

        sections.append(
            {
                "text": content,
                "metadata": metadata,
            }
        )

        content_buffer = []

    for line in text.splitlines():

        h1_match = re.match(r"^#\s+(.+?)\s*$", line)
        h2_match = re.match(r"^##\s+(.+?)\s*$", line)
        h3_match = re.match(r"^###\s+(.+?)\s*$", line)

        if h1_match:
            save_section()

            current_h1 = h1_match.group(1).strip()
            current_h2 = None
            current_h3 = None
            continue

        if h2_match:
            save_section()

            current_h2 = h2_match.group(1).strip()
            current_h3 = None
            continue

        if h3_match:
            save_section()

            current_h3 = h3_match.group(1).strip()
            continue

        content_buffer.append(line)

    # Save final section.
    save_section()

    return sections

def split_large_section(
    section: dict[str, Any],
    max_chars: int = 1200,
    overlap: int = 150,
) -> list[dict[str, Any]]:
    """
    Keep small Markdown sections intact.

    Split only sections that become too large for useful retrieval.
    """

    text = section["text"].strip()
    metadata = section["metadata"]

    if len(text) <= max_chars:
        return [
            {
                "text": text,
                "metadata": {
                    **metadata,
                    "chunk_index": 0,
                },
            }
        ]

    chunks = []
    start = 0
    chunk_index = 0

    while start < len(text):
        end = min(start + max_chars, len(text))

        # Try to avoid cutting directly in the middle of a sentence.
        if end < len(text):
            search_start = max(start, end - 250)

            sentence_end = max(
                text.rfind(". ", search_start, end),
                text.rfind("\n", search_start, end),
            )

            if sentence_end > start:
                end = sentence_end + 1

        chunk_text = text[start:end].strip()

        if chunk_text:
            chunks.append(
                {
                    "text": chunk_text,
                    "metadata": {
                        **metadata,
                        "chunk_index": chunk_index,
                    },
                }
            )

            chunk_index += 1

        if end >= len(text):
            break

        next_start = end - overlap

        # Safety against an accidental infinite loop.
        if next_start <= start:
            next_start = end

        start = next_start

    return chunks


def create_markdown_chunks(
    file_path: Union[str, Path],
    max_chars: int = 1200,
    overlap: int = 150,
) -> list[dict[str, Any]]:
    """
    Full Markdown chunking pipeline:

    Markdown
        -> heading sections
        -> oversized-section splitting
        -> metadata-aware chunks
    """

    sections = parse_markdown_sections(file_path)

    chunks = []

    for section in sections:
        section_chunks = split_large_section(
            section=section,
            max_chars=max_chars,
            overlap=overlap,
        )

        chunks.extend(section_chunks)

    return chunks