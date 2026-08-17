"""NL→SPARQL backend interface for CosmoOnto nlq/ask.py.

The default backend is the deterministic template matcher in ask.py.
This module defines the interface for alternative (e.g. LLM-based) backends
that can be substituted via `ask.py --backend llm`.

See docs/ROADMAP.md (Capability C, 'LLM hook') for the design.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class NLQBackend(ABC):
    """Abstract base class for NL→SPARQL translation backends."""

    @abstractmethod
    def translate(self, query_str: str, schema_str: str) -> str:
        """Translate a natural-language query into a SPARQL string.

        Parameters
        ----------
        query_str : str
            The user's natural-language question.
        schema_str : str
            A compact schema description of the CosmoOnto KG (classes, properties,
            example individuals) to be passed as context to the backend.

        Returns
        -------
        str
            A valid SPARQL SELECT query string (not validated before return;
            ask.py will validate via rdflib.plugins.sparql.prepareQuery before execution).

        Raises
        ------
        NotImplementedError
            If the backend is not yet implemented.
        RuntimeError
            If the backend cannot produce a valid translation.
        """
        raise NotImplementedError


class LLMBackend(NLQBackend):
    """LLM-backed NL→SPARQL translator.

    TODO: implement using an LLM API (OpenAI, Anthropic, local Ollama, etc.).

    Implementation contract:
      - Load CosmoOnto schema as a compact string (class list, property list,
        representative KG individuals) from ontology/cosmo-onto.ttl.
      - Build a system prompt instructing the LLM to output only a SPARQL
        SELECT query, using the PREFIX declarations from nlq/templates.yaml.
      - Send (system_prompt + schema_str + user_query) to the LLM API.
      - Extract the SPARQL block from the response.
      - Return the SPARQL string.
    """

    def __init__(self, model: str = "gpt-4o", api_key: str | None = None) -> None:
        self.model = model
        self.api_key = api_key

    def translate(self, query_str: str, schema_str: str) -> str:
        raise NotImplementedError(
            "LLMBackend is not yet implemented. "
            "See nlq/backends.py and docs/ROADMAP.md Capability C for the interface spec."
        )


def get_backend(name: str) -> NLQBackend:
    """Return the named backend instance."""
    if name == "llm":
        return LLMBackend()
    raise ValueError(f"Unknown backend: {name!r}. Available: 'llm'.")
