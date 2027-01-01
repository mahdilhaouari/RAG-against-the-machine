"""Save and load the index."""

from pathlib import Path

from src.models import Chunk, ChunkStore


def save_chunks(chunks: list[Chunk], index_directory: str) -> None:
    """Write the chunks in index_directory/chunks.json."""
    directory = Path(index_directory)
    directory.mkdir(parents=True, exist_ok=True)
    text = ChunkStore(chunks=chunks).model_dump_json()
    (directory / "chunks.json").write_text(text, encoding="utf-8")


def load_chunks(index_directory: str) -> list[Chunk]:
    """Read the chunks from index_directory/chunks.json."""
    path = Path(index_directory) / "chunks.json"
    text = path.read_text(encoding="utf-8")
    return ChunkStore.model_validate_json(text).chunks