import json
import os
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict

@dataclass
class Snippet:
    alias: str
    command: str
    description: str
    tags: List[str]

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(**data)

class SnippetStore:
    def __init__(self, file_path: str = "snippets.json"):
        self.file_path = file_path
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w') as f:
                json.dump([], f)

    def load_snippets(self) -> List[Snippet]:
        try:
            with open(self.file_path, 'r') as f:
                data = json.load(f)
                return [Snippet.from_dict(item) for item in data]
        except (json.JSONDecodeError, IOError):
            return []

    def save_snippets(self, snippets: List[Snippet]):
        with open(self.file_path, 'w') as f:
            json.dump([s.to_dict() for s in snippets], f, indent=4)

    def add_snippet(self, snippet: Snippet) -> bool:
        snippets = self.load_snippets()
        if any(s.alias == snippet.alias for s in snippets):
            return False
        snippets.append(snippet)
        self.save_snippets(snippets)
        return True

    def delete_snippet(self, alias: str) -> bool:
        snippets = self.load_snippets()
        new_snippets = [s for s in snippets if s.alias != alias]
        if len(new_snippets) == len(snippets):
            return False
        self.save_snippets(new_snippets)
        return True

    def find_snippets(self, tag: Optional[str] = None) -> List[Snippet]:
        snippets = self.load_snippets()
        if not tag:
            return snippets
        return [s for s in snippets if tag in s.tags]

    def get_by_alias(self, alias: str) -> Optional[Snippet]:
        snippets = self.load_snippets()
        for s in snippets:
            if s.alias == alias:
                return s
        return None