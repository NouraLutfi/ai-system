from abc import abstractmethod, ABC


class AIProvider(ABC):

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generate a response from the configured LLM provider."""
        pass
