"""Pydantic models shared by all the commands."""

from pydantic import BaseModel, Field
from typing import List
import uuid  # Universally Unique Identifier

class MinimalSource(BaseModel):
    """Location of a piece of text in a corpus file."""

    file_path: str
    first_character_index: int
    last_character_index: int


class UnansweredQuestion(BaseModel):
    """A question without its answer."""

    question_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    question: str


class AnsweredQuestion(UnansweredQuestion):
    """A question with its correct answer and sources."""

    sources: List[MinimalSource]
    answer: str


class RagDataset(BaseModel):
    """A list of questions loaded from a dataset file."""

    rag_questions: List[AnsweredQuestion | UnansweredQuestion]


class MinimalSearchResults(BaseModel):
    """The sources found for one question."""

    question_id: str
    question: str
    retrieved_sources: List[MinimalSource]


class MinimalAnswer(MinimalSearchResults):
    """The sources found and the generated answer."""

    answer: str


class StudentSearchResults(BaseModel):
    """All search results saved by search_dataset."""

    search_results: List[MinimalSearchResults]
    k: int


class StudentSearchResultsAndAnswer(BaseModel):
    """All answers saved by answer_dataset."""

    search_results: List[MinimalAnswer]
    k: int

class Chunk(MinimalSource):
    """A piece of a corpus file with its text."""

    text: str

class ChunkStore(BaseModel):
    """All the chunks saved by the index command."""

    chunks: List[Chunk]