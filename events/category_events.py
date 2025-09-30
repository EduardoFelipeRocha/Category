# events/category_events.py
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID

@dataclass(frozen=True)
class DomainEvent:
    """Classe base para todos os eventos de domínio."""
    pass

@dataclass(frozen=True)
class CategoryCreated(DomainEvent):
    """Evento disparado quando uma nova categoria é criada."""
    category_id: UUID
    name: str
    description: str
    is_active: bool
    timestamp: datetime = field(default_factory=datetime.now)

@dataclass(frozen=True)
class CategoryUpdated(DomainEvent):
    """Evento disparado quando os dados de uma categoria são atualizados."""
    category_id: UUID
    updates: dict
    timestamp: datetime = field(default_factory=datetime.now)

@dataclass(frozen=True)
class CategoryActivated(DomainEvent):
    """Evento disparado quando uma categoria é ativada."""
    category_id: UUID

@dataclass(frozen=True)
class CategoryDeactivated(DomainEvent):
    """Evento disparado quando uma categoria é desativada."""
    category_id: UUID