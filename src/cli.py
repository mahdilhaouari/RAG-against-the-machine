"""Command-line interface of the RAG system."""
from src.chunker import chunk_corpus
from src.indexer import save_chunks

class Cli:
    """Commands of the RAG system."""

    def index(
        self,
        max_chunk_size: int = 2000,
        corpus_path: str = "data/raw",
        index_directory: str = "data/processed",
    ) -> None:
        
        """Build the index from the corpus."""
        chunks = chunk_corpus(corpus_path, max_chunk_size)
        save_chunks(chunks, index_directory)
        print(f"Saved {len(chunks)} chunks in {index_directory}")
    def search(self, query: str, k: int = 10) -> None:
        """Print the k best sources for one question."""
        print(f"search: query={query}, k={k}")

    def search_dataset(
        self,
        dataset_path: str,
        k: int = 10,
        save_directory: str = "data/output/search_results",
    ) -> None:
        """Search every question of a dataset and save the results."""
        print(f"search_dataset: {dataset_path}, k={k}, {save_directory}")

    def answer(self, query: str, k: int = 10) -> None:
        """Answer one question with the retrieved sources."""
        print(f"answer: query={query}, k={k}")

    def answer_dataset(
        self,
        student_search_results_path: str,
        save_directory: str = "data/output/search_results_and_answer",
    ) -> None:
        """Answer every question of a search results file."""
        print(f"answer_dataset: {student_search_results_path}, "
              f"{save_directory}")

    def evaluate(
        self,
        student_search_results_path: str,
        dataset_path: str,
    ) -> None:
        """Print the recall@k of a search results file."""
        print(f"evaluate: {student_search_results_path}, {dataset_path}")

# search and answeer print in the terminal while search dataset
# and answer data set saves a json file 