from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from pydantic import BaseModel

class AgentResponse(BaseModel):
    """Standardized internal agent communication format."""
    output: str
    reasoning_steps: List[str]
    tokens_consumed: int
    metadata: Dict[str, Any] = {}

class BaseCognitiveAgent(ABC):
    """
    Abstract foundation for all mesh-based agents.
    Follows Strategy Pattern for interchangeable execution workflows.
    """
    
    def __init__(self, name: str, config: Optional[Dict[str, Any]] = None):
        self.name = name
        self.config = config or {}
        
    @abstractmethod
    async def invoke(self, prompt: str, context: Optional[Dict[str, Any]] = None) -> AgentResponse:
        """
        Executes the main inference cycle. Must be implemented by sub-classes.
        """
        pass

    @abstractmethod
    async def reflect(self, previous_output: str) -> str:
        """
        Self-correction loop logic implementation.
        """
        pass

    def log_diagnostic(self, message: str):
        """Concrete shared logging utility."""
        print(f"[{self.name.upper()} DIAGNOSTIC] {message}")
