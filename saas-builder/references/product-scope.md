# Product scope

Stage is a planning input, not a permission to weaken security or correctness. Infer stage only from explicit evidence; when unknown, make conservative reversible recommendations.

Idea: test customer problem and success signal before building extensive infrastructure.
Prototype: one coherent demonstrable flow, clearly label mocked and unverified behavior.
MVP/private beta: smallest usable end-to-end customer outcome, essential authorization/data integrity, operational recovery proportional to risk.
Production/growth: address demonstrated reliability, capacity, onboarding and support needs.
Enterprise: use contractual requirements and measured constraints, not a default checklist.

Choose build, simplify, reuse, validate or defer based on customer outcome, evidence, dependency, cost and reversibility. Prioritize essential behavior and safeguards; do not assume billing, SSO, advanced analytics, microservices or multi-tenancy are mandatory for every product.

For each phase describe outcome, reused components, necessary changes, dependencies, acceptance evidence and blocked decisions. Prefer vertical slices. A plan is not permission to implement or deploy.
