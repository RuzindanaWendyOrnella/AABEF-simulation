from typing import Dict, List
from .agent import Task


class BusinessModelCanvas:
    """Simple Business Model Canvas helper to generate startup tasks."""

    def __init__(self, components: Dict[str, str] = None):
        # components is a dict like {"value_proposition": "...", "customer_segments": "..."}
        self.components = components or {}

    def generate_tasks(self) -> List[Task]:
        tasks: List[Task] = []
        # MVP task
        tasks.append(Task("prepare_pitch", {"type": "MVP"}, priority=10))
        # Funding
        tasks.append(Task("reach_out_investors", {"stage": "seed"}, priority=8))
        # Partnerships
        tasks.append(Task("partner_outreach", {"targets": ["retailers", "stylists"]}, priority=6))
        # R&D
        tasks.append(Task("create_research_plan", {"focus": "recommendation_model"}, priority=5))
        return tasks
