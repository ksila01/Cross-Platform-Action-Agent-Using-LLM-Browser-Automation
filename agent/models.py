from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any

@dataclass
class EmailTask:
    action: str = "send_email"
    to: List[str] = field(default_factory=list)
    cc: List[str] = field(default_factory=list)
    bcc: List[str] = field(default_factory=list)
    subject: Optional[str] = None
    body: Optional[str] = None
    attachments: List[str] = field(default_factory=list)
    send_at: Optional[str] = None  # ISO datetime

@dataclass
class Step:
    name: str
    params: Dict[str, Any] = field(default_factory=dict)
    retry: int = 1
    timeout_ms: int = 15000

@dataclass
class ActionPlan:
    steps: List[Step]
