from pathlib import Path
from typing import Optional
import re


OWNER = "Anurag Kumar"


def clean_text(text: str) -> str:
    """
    Clean and normalize text while preserving formatting.
    """
    text = text.strip()

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text


_MD_POINTER_LINE_RE = re.compile(
    r"^(?:[-*]\s+`[^`]+\.md`(?:\s*[—-].*)?|---+|for (?:more|additional) information,?\s*retrieve:?|these documents should complement one another\.?)$",
    re.IGNORECASE,
)


def is_pointer_stub(text: str) -> bool:
    """Return True when a section only lists `.md` file references or dividers."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return True
    has_md_pointer = any(".md`" in line for line in lines)
    if not has_md_pointer:
        return all(re.match(r"^---+$", line) for line in lines)
    return all(_MD_POINTER_LINE_RE.match(line) for line in lines)


def infer_document_type(
    file_path: Path,
    project: Optional[str]
) -> str:
    """
    Infer document type from file location.
    """

    if project:
        return "project"

    parts = [p.lower() for p in file_path.parts]

    if "profile" in parts:
        return "profile"

    if "resume" in parts:
        return "resume"

    if "interview" in parts:
        return "interview"

    return "knowledge"


def _split_text(
    text: str,
    max_chars: int = 1200,
    overlap: int = 150,
) -> list[str]:
    if max_chars <= 0 or len(text) <= max_chars:
        return [text]

    parts = []
    start = 0

    while start < len(text):
        end = min(start + max_chars, len(text))

        if end < len(text):
            search_start = max(start, end - 250)
            boundary = max(
                text.rfind(". ", search_start, end),
                text.rfind("\n", search_start, end),
            )
            if boundary > start:
                end = boundary + 1

        piece = text[start:end].strip()
        if piece:
            parts.append(piece)

        if end >= len(text):
            break

        next_start = end - overlap
        if next_start <= start:
            next_start = end
        start = next_start

    return parts


def load_markdown(
    path: str,
    project: Optional[str] = None,
    max_chars: int = 1200,
    overlap: int = 150,
):
    """
    Parse markdown into metadata-aware chunks.

    Each heading becomes one or more semantic chunks (splitting only
    sections larger than ``max_chars``).
    """

    file_path = Path(path)

    content = file_path.read_text(
        encoding="utf-8"
    ).strip()

    if not content:
        print(
            f"Warning: {file_path.name} is empty."
        )
        return []

    chunks = []

    current_h1 = None
    current_h2 = None
    current_level = 0

    current_section = "Overview"
    current_lines = []

    chunk_counter = 0

    document_type = infer_document_type(
        file_path,
        project
    )

    document_title = (
        project
        if project
        else file_path.stem.replace(
            "_",
            " "
        ).title()
    )

    def save_section():
        nonlocal current_lines
        nonlocal chunk_counter

        text = clean_text(
            "\n".join(current_lines)
        )

        if not text or is_pointer_stub(text):
            current_lines = []
            return

        if current_level <= 1:
            parent_section = None
        elif current_level == 2:
            parent_section = current_h1
        else:
            parent_section = current_h2 or current_h1

        for part in _split_text(text, max_chars=max_chars, overlap=overlap):
            metadata = {
                "source": file_path.name,
                "document_type": document_type,
                "document_title": document_title,
                "section": current_section,
                "parent_section": parent_section,
                "owner": OWNER,
                "chunk_index": chunk_counter
            }

            if project:
                metadata["project"] = project

            chunks.append(
                {
                    "text": part,
                    "metadata": metadata
                }
            )

            chunk_counter += 1

        current_lines = []

    for line in content.splitlines():

        stripped_line = line.strip()

        heading_match = re.match(
            r"^(#{1,6})\s+(.+)$",
            stripped_line
        )

        if heading_match:

            save_section()

            level = len(
                heading_match.group(1)
            )

            heading = (
                heading_match
                .group(2)
                .strip()
            )

            if level == 1:
                current_h1 = heading
                current_h2 = None

            elif level == 2:
                current_h2 = heading

            current_level = level
            current_section = heading

            current_lines = []

        else:
            current_lines.append(line)

    save_section()

    # Fallback for documents without headings
    if not chunks and content:

        for part in _split_text(clean_text(content), max_chars=max_chars, overlap=overlap):
            metadata = {
                "source": file_path.name,
                "document_type": document_type,
                "document_title": document_title,
                "section": "Overview",
                "parent_section": None,
                "owner": OWNER,
                "chunk_index": chunk_counter
            }

            if project:
                metadata["project"] = project

            chunks.append(
                {
                    "text": part,
                    "metadata": metadata
                }
            )
            chunk_counter += 1

    return chunks


def build_embedding_text(
    chunk: dict
) -> str:
    """
    Build richer text for embedding generation.

    Instead of embedding only:

        RabbitMQ is used...

    We embed:

        Project: ReadyBuy
        Document: ReadyBuy
        Section: RabbitMQ

        RabbitMQ is used...
    """

    metadata = chunk["metadata"]

    parts = []

    if metadata.get("project"):
        parts.append(
            f"Project: {metadata['project']}"
        )

    if metadata.get("document_title"):
        parts.append(
            f"Document: {metadata['document_title']}"
        )

    if metadata.get("parent_section"):
        parts.append(
            f"Parent Section: {metadata['parent_section']}"
        )

    if metadata.get("section"):
        parts.append(
            f"Section: {metadata['section']}"
        )

    parts.append(chunk["text"])

    return "\n".join(parts)