**Overview**

This repository demonstrates a minimal autonomous agent architecture for a wardrobe-management startup (IDrobe). The architecture is intentionally small so it can be extended for research or production.

- Agent (sense-plan-act): `Agent` observes environment snapshots and uses a lightweight `Planner` to queue tasks and an `Executor` to perform them.
- Environment/Simulator: `IDrobeSimulator` models inventory operations and simple business services (outfit suggestions, marketing message generation).

This structure maps to production subsystems:

- Sense: event stream or periodic polling from databases and user interactions.
- Plan: task queueing, priority & constraints, cost models, and safety checks.
- Act: adapters to external APIs (inventory DB, recommendation models, email/CRM, order systems).

Safety & governance notes

- Add explicit action authorization, rate limits, and human approval for critical actions (fulfillment, pricing changes).
- Audit logs and deterministic replay for every autonomous decision.
- Privacy considerations for user data and opt-ins for marketing.
