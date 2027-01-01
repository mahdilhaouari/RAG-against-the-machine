"""Cut the corpus files into chunks."""

from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.models import Chunk

from tqdm import tqdm

PYTHON_SEPARATORS = [
    "\nclass ", "\ndef ", "\nasync def ",
    "\n    def ", "\n    async def ",
    "\n\n", "\n", " ", "",
]
MARKDOWN_SEPARATORS = [
    "\n# ", "\n## ", "\n### ", "\n#### ",
    "\n```\n", "\n\n", "\n", " ", "",
]


def chunk_text(text: str, file_path: str, max_chunk_size: int) -> list[Chunk]:
    """Cut one text with the strategy of its file type."""
    if Path(file_path).suffix == ".py":
        separators = PYTHON_SEPARATORS
    else:
        separators = MARKDOWN_SEPARATORS
    splitter = RecursiveCharacterTextSplitter(
        separators=separators,
        chunk_size=min(1000, max_chunk_size),
        chunk_overlap=0,
        strip_whitespace=False,
    )
    chunks = []
    start = 0
    for piece in splitter.split_text(text):
        end = start + len(piece)
        if piece.strip():
            chunks.append(Chunk(
                file_path=file_path,
                first_character_index=start,
                last_character_index=end,
                text=piece,
            ))
        start = end
    return chunks

def chunk_corpus(corpus_path: str, max_chunk_size: int) -> list[Chunk]:
    """Cut every .py, .md and .txt file of a folder."""
    paths = []
    for path in sorted(Path(corpus_path).rglob("*")):
        if path.is_file() and path.suffix in (".py", ".md", ".txt"):
            paths.append(path)
    chunks = []
    for path in tqdm(paths, desc="Chunking"):
        text = path.read_text(encoding="utf-8", errors="replace")
        chunks.extend(chunk_text(text, path.as_posix(), max_chunk_size))
    return chunks