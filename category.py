# category.py
from __future__ import annotations
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Any
from uuid import UUID

from events.category_events import (
    CategoryCreated, 
    CategoryUpdated,
    CategoryActivated,
    CategoryDeactivated,
    DomainEvent
)

@dataclass
class Category:
    name: str
    description: str
    is_active: bool = True
    id: UUID = field(default_factory=uuid.uuid4)
    # Usamos repr=False para não poluir a representação do objeto.
    # default_factory=list garante que cada instância tenha sua própria lista.
    events: List[DomainEvent] = field(default_factory=list, repr=False)

    def __post_init__(self):
        """Método executado após a inicialização para validação e registro de evento."""
        self.validate()
        self._register_event(
            CategoryCreated(
                category_id=self.id,
                name=self.name,
                description=self.description,
                is_active=self.is_active
            )
        )

    def validate(self):
        """Realiza validações básicas nos atributos da entidade."""
        if not self.name or len(self.name) > 255:
            raise ValueError("Name is required and must be less than 255 characters")
        if self.description is None:
            raise ValueError("Description cannot be null")

    def _register_event(self, event: DomainEvent):
        """Adiciona um evento à lista de eventos da instância."""
        self.events.append(event)

    def update(self, name: str, description: str):
        """Atualiza o nome e a descrição e registra um evento."""
        self.name = name
        self.description = description
        self.validate()
        self._register_event(
            CategoryUpdated(
                category_id=self.id,
                updates={"name": name, "description": description}
            )
        )

    def activate(self):
        """Ativa a categoria e registra um evento."""
        if not self.is_active:
            self.is_active = True
            self._register_event(CategoryActivated(category_id=self.id))

    def deactivate(self):
        """Desativa a categoria e registra um evento."""
        if self.is_active:
            self.is_active = False
            self._register_event(CategoryDeactivated(category_id=self.id))

    # --- Parte 1.1: Serialização ---
    def to_dict(self) -> Dict[str, Any]:
        """Serializa a entidade para um dicionário."""
        return {
            "class_name": self.__class__.__name__,
            "id": str(self.id),
            "name": self.name,
            "description": self.description,
            "is_active": self.is_active,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Category":
        """Reconstrói uma instância da entidade a partir de um dicionário."""
        if data.get("class_name") != cls.__name__:
            raise ValueError("Invalid dictionary for class reconstruction")
        
        # Recriamos a instância sem disparar o evento de criação novamente.
        # A lógica de eventos é para objetos "vivos" no domínio.
        return cls(
            id=uuid.UUID(data["id"]),
            name=data["name"],
            description=data["description"],
            is_active=data["is_active"],
            events=[] # A reconstrução não carrega eventos passados.
        )