"""
TeacherGuard - ML Regression Prevention via Safe Fine-Tuning Cycles

Part of Guard8.ai Ecosystem
"""

from .teacher_guard import (
    TeacherGuard,
    TestCase,
    TrainingResult,
    AuditEntry,
    TrainingStatus,
    create_teacher_guard,
)

__version__ = "0.1.0"
__all__ = [
    "TeacherGuard",
    "TestCase",
    "TrainingResult",
    "AuditEntry",
    "TrainingStatus",
    "create_teacher_guard",
]
