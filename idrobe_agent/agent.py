from dataclasses import dataclass
from typing import Any, Dict, List, Optional
import time
import logging

logger = logging.getLogger(__name__)


@dataclass
class Task:
    name: str
    params: Dict[str, Any]
    priority: int = 0


class Planner:
    """Very small planner: chooses next task from a queue or generates tasks."""

    def __init__(self):
        self.task_queue: List[Task] = []

    def add(self, task: Task):
        self.task_queue.append(task)
        self.task_queue.sort(key=lambda t: -t.priority)

    def next(self) -> Optional[Task]:
        if not self.task_queue:
            return None
        return self.task_queue.pop(0)


class Executor:
    """Execute tasks against a provided environment (simulator)."""

    def __init__(self, env):
        self.env = env

    def run(self, task: Task) -> Dict[str, Any]:
        logger.info("Executing task: %s", task.name)
        method = getattr(self, f"_do_{task.name}", None)
        if not method:
            return {"status": "error", "reason": "unknown_task"}
        return method(task.params)

    def _do_ingest_inventory(self, params):
        items = params.get("items", [])
        count = 0
        for it in items:
            self.env.add_item(it)
            count += 1
        return {"status": "ok", "added": count}

    def _do_suggest_outfit(self, params):
        occasion = params.get("occasion")
        # Use recommender if available
        try:
            recommender = NearestNeighbourRecommender(self.env.inventory)
            suggestions = recommender.recommend(occasion=occasion, n_suggestions=1)
            suggestion = suggestions[0]['outfit'] if suggestions else self.env.suggest_outfit(occasion=occasion)
        except Exception:
            suggestion = self.env.suggest_outfit(occasion=occasion)
        try:
            write_audit({"action": "suggest_outfit", "occasion": occasion, "count": len(suggestion) if isinstance(suggestion, list) else 1})
        except Exception:
            pass
        return {"status": "ok", "suggestion": suggestion}

    def _do_prepare_marketing(self, params):
        audience = params.get("audience", "all")
        message = self.env.prepare_marketing(audience)
        # audit the marketing message
        try:
            write_audit({"action": "prepare_marketing", "audience": audience, "message": message})
        except Exception:
            pass
        return {"status": "ok", "message": message}

    def _do_prepare_pitch(self, params):
        pitch_type = params.get("type", "MVP")
        pitch = {"title": "IDrobe MVP Pitch", "type": pitch_type, "slides": 8}
        try:
            write_audit({"action": "prepare_pitch", "pitch": pitch})
        except Exception:
            pass
        return {"status": "ok", "pitch": pitch}

    def _do_reach_out_investors(self, params):
        stage = params.get("stage", "seed")
        # simulate a contact list and outreach result
        contacts = ["investorA@example.com", "investorB@example.com"]
        results = [{"contact": c, "status": "emailed"} for c in contacts]
        try:
            write_audit({"action": "reach_out_investors", "stage": stage, "results": results})
        except Exception:
            pass
        return {"status": "ok", "results": results}

    def _do_partner_outreach(self, params):
        targets = params.get("targets", [])
        outreach = [{"target": t, "status": "contacted"} for t in targets]
        try:
            write_audit({"action": "partner_outreach", "targets": targets, "outreach": outreach})
        except Exception:
            pass
        return {"status": "ok", "outreach": outreach}

    def _do_create_research_plan(self, params):
        focus = params.get("focus", "")
        plan = {"focus": focus, "milestones": ["data_ingest", "baseline_model", "evaluation"]}
        try:
            write_audit({"action": "create_research_plan", "plan": plan})
        except Exception:
            pass
        return {"status": "ok", "plan": plan}


class Agent:
    def __init__(self, env, name: str = "idrobe-agent"):
        self.env = env
        self.planner = Planner()
        self.executor = Executor(env)
        self.name = name
        self.bmc = BusinessModelCanvas()

    def observe(self):
        return self.env.snapshot()

    def step(self):
        # Simple sense-plan-act loop
        obs = self.observe()
        # Basic reactive generation: if low inventory, create ingest task
        if obs.get("inventory_count", 0) < 3:
            # generate a synthetic ingest from a catalog
            self.planner.add(Task("ingest_inventory", {"items": self.env.sample_catalog(3)}, priority=10))

        # periodic tasks
        self.planner.add(Task("suggest_outfit", {"occasion": "casual"}, priority=5))
        self.planner.add(Task("prepare_marketing", {"audience": "subscribers"}, priority=1))

        # inject business tasks from the Business Model Canvas occasionally
        bmc_tasks = self.bmc.generate_tasks()
        for t in bmc_tasks:
            self.planner.add(t)

        task = self.planner.next()
        if not task:
            return {"idle": True}
        result = self.executor.run(task)
        return {"task": task.name, "result": result}

    def run(self, steps: int = 5, delay: float = 1.0):
        for i in range(steps):
            res = self.step()
            logger.info("Step %d result: %s", i + 1, res)
            # write an audit entry for each step
            try:
                write_audit({"agent": self.name, "step": i + 1, "result": res})
            except Exception:
                pass
            time.sleep(delay)
