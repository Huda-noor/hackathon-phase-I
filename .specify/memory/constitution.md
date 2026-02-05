# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (MANDATORY)
**No code without approved specifications.**

- All development work MUST follow: Constitution → Specs → Plan → Tasks → Implement
- No agent may write production code without approved specs and tasks
- Specifications must include: Scope, Acceptance Criteria, NFRs, Quality Gates
- Plans must document: Architecture Decisions, Interfaces, Data Management, Risks
- Tasks must be dependency-ordered and testable with explicit acceptance criteria
- Refinements occur at spec level; code cannot diverge from approved specifications

### II. Agent Behavior Rules
**Strict compliance with specifications.**

- **No manual coding by humans**: All code is agent-generated from specifications
- **No feature invention**: Agents cannot add features not in approved specs
- **No deviation from specifications**: Implementation must match requirements exactly
- **No forward-phase leakage**: Future-phase features cannot appear in earlier phases
- **No backward breaking changes**: Phased releases must remain compatible

### III. Phase Governance
**Strict phase isolation and scope compliance.**

**Phase I**: Single FastAPI service with Neon DB, OpenAI Agents SDK, basic todo CRUD
- Infrastructure: Docker, local/dev deployment
- API: FastAPI with SQLModel, single database schema
- Testing: Unit and integration tests for todo operations
- Scope: Basic todo CRUd with user management, task persistence

**Phase II**: Frontend integration with Next.js
- Add: Next.js UI, API Gateway pattern, enhanced authentication
- Keep: Same backend service, no microservices yet
- Test: End-to-end workflows, frontend-backend integration

**Phase III**: Message queuing and service decomposition
- Add: Kafka for event streaming, separate services (tasks, users, notifications)
- Preserve: Existing API contracts, backward compatibility
- Migrate: Monolith → microservices with event-driven patterns

**Phase IV**: Service orchestration and scalability
- Add: Kubernetes deployment, Dapr for service mesh, load balancing
- Optimize: Distributed tracing, health checks, auto-scaling
- Scale: Multi-region considerations, performance optimization

**Phase V**: Observability and intelligence enhancement
- Add: Advanced monitoring, Prometheus/Grafana, AI-driven insights
- Enhance: Predictive task ordering, smart categorization, analytics
- Polish: Security hardening, documentation, operational runbooks

### IV. Technology Constraints
**Tiered technology adoption across phases.**

**Phase I Technologies** (Mandatory):
- Backend: Python 3.11+, FastAPI, SQLModel, Pydantic v2
- Database: Neon PostgreSQL with connection pooling
- AI: OpenAI GPT-4, OpenAI Agents SDK, MCP Server
- Testing: pytest, pytest-asyncio, pytest-cov, httpx
- Development: Docker, Docker Compose, pre-commit hooks, ruff, mypy

**Phase II Technologies** (Permitted):
- Frontend: Next.js 14+, React 18, TypeScript, Tailwind CSS, shadcn/ui
- API Gateway: FastAPI with CORS, rate limiting, request validation
- Auth: JWT tokens, middleware-based authentication

**Phase III Technologies** (Permitted):
- Messaging: Apache Kafka, kafka-python or confluent-kafka
- Services: Separate Docker containers, service discovery
- Events: Event-driven architecture, eventual consistency

**Phase IV Technologies** (Permitted):
- Orchestration: Kubernetes, Helm charts, ConfigMaps
- Service Mesh: Dapr, distributed tracing
- Observability: Structured logging, health endpoints

**Phase V Technologies** (Permitted):
- Monitoring: Prometheus, Grafana dashboards, OpenTelemetry
- Intelligence: Advanced OpenAI function calling, embeddings
- Analytics: TimescaleDB for metrics, data visualization

**Technology Selection Principles**:
- **Python for backend**: Type hints, async/await, modern Python features
- **FastAPI for APIs**: Automatic OpenAPI docs, dependency injection, validation
- **SQLModel for ORM**: Type-safe database models, Pydantic integration
- **Neon for database**: Serverless Postgres, branching, scale-to-zero
- **OpenAI Agents SDK**: Structured agent workflows, function calling
- **Docker for containerization**: Multi-stage builds, production-ready images
- **Kafka for messaging**: Guaranteed delivery, replay capability
- **Kubernetes for orchestration**: Declarative deployment, auto-scaling
- **Dapr for service mesh**: Sidecar pattern, pluggable components

### V. Quality Principles
**Continuous improvement through clean architecture.**

**Clean Architecture**:
- **Independent Frameworks**: Frameworks (FastAPI) are implementation details
- **Testable Business Rules**: Core logic independent of external concerns
- **UI Independence**: UI can change without affecting business rules
- **Database Independence**: Db implementation can change (SQLModel allows this)
- **External Agency Independence**: External concerns (AI, APIs) are isolated

**Stateless Services**:
- Services must be horizontally scalable (no server affinity)
- Session data in JWT or external cache (Redis)
- Configuration via environment variables (12-factor app)
- No local state on disk (use object storage if needed)

**Domain-Driven Design**:
- Entities with rich domain logic (SQLModel Base models)
- Value objects for immutable concepts (Pydantic models)
- Repositories for data access (abstract interface)
- Services for business logic (FastAPI service layer)
- Aggregate roots for consistency boundaries

**Testing Strategy**:
- **Unit tests**: Fast, isolated, test business logic (95%+ coverage target)
- **Integration tests**: API endpoints, database interactions, AI calls
- **Contract tests**: Service boundaries, message schemas, API versioning
- **E2E tests**: User workflows, critical paths (Phase II+ for frontend)
- **Performance tests**: Load testing, latency measurements (Phase IV+)

**Code Quality**:
- **Type safety**: Mypy strict mode, Pydantic validation everywhere
- **Linting**: Ruff for fast linting and formatting
- **Security**: Bandit for security scanning, no hardcoded secrets
- **Documentation**: Type hints, openapi.json, README, docstrings
- **Pre-commit**: Automated checks before git commits

**Deployment Pipeline**:
- **CI/CD**: GitHub Actions or similar, automated testing
- **Environments**: Dev, Staging, Production parity
- **Migrations**: Alembic for database schema changes, zero-downtime
- **Rollbacks**: Database backups, blue-green deployment capability
- **Monitoring**: Health checks, error tracking, alerting

## Governance

### Amendment Procedure
Changes to this constitution require:

1. **Proposal**: Document rationale, impact analysis, affected phases
2. **Review**: All stakeholders review (significant changes need approval)
3. **Versioning**: Increment version number following semantic versioning
4. **Propagation**: Update all dependent artifacts (specs, plans, tasks)
5. **Validation**: Verify no phase violations or feature leakage

**Versioning Policy**:
- **MAJOR** (X.0.0): Breaking changes to development process or phase definitions
- **MINOR** (X.Y.0): New principles or significant additions to existing ones
- **PATCH** (X.Y.Z): Clarifications, corrections, non-breaking improvements

### Compliance Review
- **Feature specs** must include Constitution Check section
- **Plans** must reference relevant principles and constraints
- **Tasks** must demonstrate adherence to phase boundaries
- **PR reviews** must verify no violations of agent behavior rules
- **Architecture reviews** at phase transitions to ensure compliance

### Deviation Process
In exceptional circumstances:
1. Document the deviation with technical justification
2. Create ADR (Architectural Decision Record) explaining trade-offs
3. Obtain approval from project architect
4. Create remediation plan to bring back into compliance
5. Update specifications to reflect reality

**Version**: 1.0.0 | **Ratified**: 2025-01-28 | **Last Amended**: 2025-01-28
