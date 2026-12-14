"""Modelo de datos para registrar operaciones reversibles en la pila."""

from typing import Any


class Operacion:
    """Representa una acción del operador que puede ser revertida (Deshacer)."""

    def __init__(self, tipo: str, dato_afectado: Any, estado_anterior: Any) -> None:
        """Guarda el tipo de operación, el objeto afectado y su estado previo."""
        self.tipo: str = tipo
        self.dato_afectado: Any = dato_afectado
        self.estado_anterior: Any = estado_anterior

    def __str__(self) -> str:
        """Retorna una descripción breve de la operación registrada."""
        return f"Operacion(tipo={self.tipo}, estado_anterior={self.estado_anterior})"
