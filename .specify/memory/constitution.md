<!--
Sync Impact Report
==================
Version Change: 0.0.0 → 1.0.0
Initial Creation: First constitution for Hackathon II Phase I project
Rationale: MAJOR version (1.0.0) - Initial ratification of governing principles

Modified Principles: N/A (initial creation)
Added Sections:
  - 11 Core Principles (Phase Scope, SDD Discipline, Feature Constraints, Console UX,
    Data & Domain Modeling, Code Quality, Error Handling, Python Standards, Documentation,
    Forward Compatibility, Evaluation Mindset)
  - Development Workflow section
  - Quality Gates section
  - Governance section

Removed Sections: N/A (initial creation)

Templates Requiring Updates:
  ✅ .specify/templates/spec-template.md - Aligned (verified compatibility with phase I constraints)
  ✅ .specify/templates/plan-template.md - Aligned (constitution check section compatible)
  ✅ .specify/templates/tasks-template.md - Aligned (task structure supports phase I approach)

Follow-up TODOs: None
-->

# Hackathon II (Phase I) Constitution

## Core Principles

### I. Phase Scope & Intent

This phase is strictly limited to a **single-user, in-memory, Python console application**.

**Non-Negotiable Rules:**
- NO databases, web frameworks, networking, or authentication
- All data MUST exist only during runtime and be lost on program exit
- Focus on correctness, clarity, and spec-driven discipline over feature expansion

**Rationale:** Phase I establishes the foundation for spec-driven development practices. By constraining scope to a simple console app, we eliminate infrastructure complexity and focus purely on workflow discipline, testable specifications, and code generation quality. This creates a baseline for evaluating the effectiveness of Spec-Kit Plus before scaling to web, AI, or cloud phases.

### II. Spec-Driven Development Discipline

All development MUST follow the **Spec → Plan → Tasks → Implement** workflow.

**Non-Negotiable Rules:**
- Code MUST NEVER be written manually by the human developer
- If implementation is incorrect or incomplete, the **spec must be refined**, not the code edited directly
- Specifications are the source of truth; code is a generated artifact
- Every feature begins with `/sp.specify`, proceeds through `/sp.plan` and `/sp.tasks`, then `/sp.implement`

**Rationale:** The primary goal of Phase I is to validate and refine spec-driven development practices. Manual code editing bypasses this validation and defeats the purpose of the hackathon. By enforcing spec-first discipline, we ensure that AI-generated code quality can be accurately measured and improved through better specifications rather than human intervention.

### III. Feature Constraints (Phase I Only)

The application MUST support exactly the following basic features:

**Mandatory Features:**
- Add Task (title required, description optional)
- View Task List
- Update Task
- Delete Task
- Mark Task as Complete / Incomplete

**Prohibited Features:**
No advanced, intermediate, AI, cloud, or persistence features are allowed in Phase I. This includes but is not limited to: task filtering, sorting, search, categories, tags, priorities, due dates, recurring tasks, multi-user support, file export, database storage, web interface, or AI integration.

**Rationale:** Feature creep is the primary risk in proof-of-concept projects. By explicitly limiting features to the bare minimum CRUD operations, we maintain focus on the spec-driven workflow quality rather than application complexity. Each prohibited feature represents a future phase where additional complexity can be validated after Phase I succeeds.

### IV. Console UX Principles

Interaction MUST be text-based via standard input/output.

**Non-Negotiable Rules:**
- Menus and prompts MUST be clear, numbered, and user-friendly
- Every user action MUST produce a clear success or error message
- Tasks MUST be displayed with:
  - Unique ID (integer, incremental)
  - Title (non-empty string)
  - Completion status (visual indicator: [✓] / [ ] or Completed / Pending)
- Input validation MUST prevent crashes; invalid input returns user to menu with helpful error

**Rationale:** Console UX is often neglected in proofs-of-concept, leading to poor user experience even in simple applications. Clear, consistent interaction patterns demonstrate that spec-driven development can produce polished user experiences. This also serves as a template for UX specifications in future phases where interface complexity increases.

### V. Data & Domain Modeling Rules

Tasks MUST be represented using clear Python domain models.

**Non-Negotiable Rules:**
- Use dataclass or standard class for Task entity
- Each task MUST have:
  - `id`: int (unique, auto-incremented, immutable after creation)
  - `title`: str (required, non-empty)
  - `description`: str (optional, may be empty)
  - `completed`: bool (default False)
- Task storage MUST be an in-memory collection (list or dict)
- No database, file persistence, or serialization in Phase I

**Rationale:** Clear domain modeling is essential even in simple applications. By mandating explicit data structures, we ensure that specifications translate to well-structured code. The simplicity of the Phase I model (4 fields, in-memory storage) provides a baseline for measuring how well specs capture domain requirements before introducing persistence complexity.

### VI. Code Quality & Architecture

Follow clean code principles appropriate for a console application.

**Non-Negotiable Rules:**
- Separation of concerns: UI logic (input/output) MUST be separate from business logic (task operations)
- Small, readable functions (max ~20-30 lines; single responsibility)
- Clear naming (no abbreviations except standard ones like `id`, `desc`)
- Organize code into logical modules under `/src`:
  - `src/models/` for domain entities
  - `src/services/` for business logic
  - `src/ui/` or `src/cli/` for console interaction
  - `src/main.py` as entry point
- NO over-engineering: Avoid abstractions, patterns, or frameworks not justified by Phase I scope

**Rationale:** Clean architecture demonstrates that AI-generated code can be maintainable and well-structured, not just functional. By requiring separation of concerns even in a simple app, we validate that specs can capture architectural intent. The explicit ban on over-engineering prevents premature abstractions that would obscure the effectiveness of the spec-driven approach.

### VII. Error Handling & Validation

Gracefully handle all user input and edge cases.

**Non-Negotiable Rules:**
- Validate user input:
  - Invalid menu options → display error, re-prompt
  - Non-existent task IDs → clear error message, return to menu
  - Empty task titles → reject with explanation, re-prompt
- Prevent crashes caused by bad input (non-numeric input where numbers expected, etc.)
- Edge cases MUST be handled:
  - Operations on empty task list (view, update, delete) → inform user gracefully
  - Invalid updates/deletes → specific error messages
- All errors display helpful messages, then return to main menu (never crash/exit)

**Rationale:** Robust error handling is often deferred to later phases, resulting in fragile prototypes. By requiring comprehensive input validation and error handling in Phase I, we validate that specifications can capture defensive programming requirements. This also ensures the generated application is genuinely usable, not just a happy-path demo.

### VIII. Python & Tooling Standards

Target modern Python with minimal external dependencies.

**Non-Negotiable Rules:**
- Target Python 3.13+ (use modern syntax: match/case, type hints, dataclasses)
- Use standard library ONLY (no external packages in Phase I)
- Project MUST be runnable using: `python -m src.main` or `python src/main.py`
- Follow UV-compatible project layout where applicable (pyproject.toml optional for Phase I)
- PEP 8 compliance (enforced via generated code quality)

**Rationale:** Modern Python features (type hints, dataclasses, pattern matching) improve code clarity and serve as a test of whether specs can guide use of language-specific best practices. Standard library limitation eliminates dependency management complexity, focusing evaluation on code generation quality rather than package integration. Targeting Python 3.13 ensures the codebase is forward-compatible.

### IX. Documentation & Deliverables

Maintain clear, minimal documentation.

**Non-Negotiable Rules:**
- README.md MUST include:
  - Project purpose (1-2 sentences)
  - How to run the app (exact command)
  - Example usage (sample interaction demonstrating all features)
- Maintain a history of specs in `specs/` folder following Spec-Kit Plus structure
- CLAUDE.md MUST clearly instruct Claude Code how to work with this project
- Code comments only where logic is non-obvious (prefer self-documenting code)

**Rationale:** Documentation is a critical deliverable often neglected in prototypes. By requiring a minimal but complete README, we demonstrate that spec-driven development can produce deployable artifacts, not just code. Spec history preservation is essential for evaluating spec evolution and refinement patterns across the hackathon phases.

### X. Forward Compatibility Principle

Decisions should not block future phases (web, AI, cloud), but Phase I MUST remain simple and self-contained.

**Non-Negotiable Rules:**
- NO premature abstractions for databases, APIs, or agents
- NO placeholder code for future features (no empty functions, TODO comments for Phase II/III)
- Architecture choices SHOULD be reversible or extensible (e.g., separating business logic from UI enables future API layer)
- Phase I code is a complete, standalone application; future phases may refactor or replace, not just extend

**Rationale:** Forward compatibility without premature abstraction is a critical architectural skill. By explicitly banning placeholder code while encouraging reversible decisions, we validate that specs can capture appropriate-scope architecture. This principle ensures Phase I delivers a complete product while acknowledging it's part of a larger roadmap.

### XI. Evaluation Mindset

This phase will be judged on spec-driven development effectiveness, not application complexity.

**Success Criteria:**
- **Spec Clarity & Completeness**: Can a human/AI reader understand exactly what to build from the spec alone?
- **Correct Use of Spec-Kit Plus Workflow**: Were all workflow commands (`/sp.specify`, `/sp.plan`, `/sp.tasks`, `/sp.implement`) used correctly?
- **Functional Correctness of Generated Code**: Does the generated application work without manual code edits?
- **Clean, Understandable Console UX**: Is the application genuinely usable and polished, or just a proof-of-concept demo?

**Rationale:** Evaluation criteria MUST align with project goals. Phase I is not about building a sophisticated todo app; it's about validating that Spec-Kit Plus can produce high-quality code from high-quality specifications. These criteria ensure focus remains on the workflow, not the application.

## Development Workflow

### Specification Phase

1. User describes feature in natural language
2. Execute `/sp.specify` to generate `specs/<feature>/spec.md`
3. Spec MUST include:
   - User scenarios with acceptance criteria (Given/When/Then format)
   - Functional requirements with clear MUST/SHOULD language
   - Edge cases and error scenarios
   - Success criteria (measurable outcomes)
4. Review and refine spec until it is unambiguous

### Planning Phase

1. Execute `/sp.plan` to generate implementation plan in `specs/<feature>/plan.md`
2. Plan MUST include:
   - Technical context (Python 3.13, standard library, console app)
   - Constitution check (verify compliance with Phase I principles)
   - Project structure (source organization under `src/`)
   - Implementation approach (architecture decisions)
3. If architectural decisions are significant (affects multiple features or future phases), suggest ADR via `/sp.adr`

### Task Generation Phase

1. Execute `/sp.tasks` to generate `specs/<feature>/tasks.md`
2. Tasks MUST be:
   - Organized by user story (enables independent testing)
   - Specific with exact file paths
   - Marked [P] if parallelizable
   - Testable (clear completion criteria)
3. Include acceptance tests for each user story

### Implementation Phase

1. Execute `/sp.implement` to generate code based on tasks
2. Code MUST be generated by AI, never manually written
3. If implementation is incorrect:
   - STOP implementation
   - Identify spec ambiguity or incompleteness
   - Refine spec
   - Regenerate plan/tasks/implementation
4. Verify generated code runs without errors: `python -m src.main`

## Quality Gates

### Pre-Planning Gates

- [ ] Spec includes all user scenarios with acceptance criteria
- [ ] Functional requirements are testable (MUST/SHOULD with clear outcomes)
- [ ] Edge cases and error scenarios documented
- [ ] Success criteria defined and measurable

### Pre-Implementation Gates

- [ ] Plan includes constitution check (all Phase I principles verified)
- [ ] Technical context matches Phase I constraints (Python 3.13, standard lib, console app)
- [ ] Project structure defined with exact paths under `src/`
- [ ] Tasks are specific, testable, and organized by user story

### Pre-Delivery Gates

- [ ] Application runs via `python -m src.main` without errors
- [ ] All five mandatory features work (Add, View, Update, Delete, Mark Complete)
- [ ] Input validation prevents crashes (invalid menu, bad IDs, empty titles)
- [ ] Error messages are clear and helpful
- [ ] README includes purpose, run instructions, example usage
- [ ] No manual code edits (all code generated via `/sp.implement`)

## Governance

### Amendment Process

1. Propose amendment with rationale (why current principles inadequate)
2. Document which templates/workflows affected
3. Update constitution with version bump:
   - MAJOR: Backward-incompatible principle removals or redefinitions
   - MINOR: New principle added or materially expanded guidance
   - PATCH: Clarifications, wording fixes, non-semantic refinements
4. Propagate changes to affected templates (spec, plan, tasks)
5. Create ADR if amendment represents significant architectural decision

### Versioning Policy

- Constitution follows semantic versioning: MAJOR.MINOR.PATCH
- Each amendment updates `Last Amended` date to ISO format (YYYY-MM-DD)
- `Ratified` date remains unchanged (original adoption date)

### Compliance Review

- All specifications MUST reference this constitution
- Plan phase MUST include constitution check section
- Non-compliance MUST be justified in plan's "Complexity Tracking" section
- Unjustified violations block implementation phase

### Complexity Justification

When a feature requires violating Phase I principles (e.g., needs external library, requires persistence):

1. Document violation in plan's "Complexity Tracking" table
2. Explain why needed (specific problem requiring exception)
3. Explain why simpler alternative rejected (e.g., why standard lib insufficient)
4. Get explicit user approval before proceeding
5. Consider if violation indicates feature belongs in Phase II/III instead

**Version**: 1.0.0 | **Ratified**: 2025-12-15 | **Last Amended**: 2025-12-15
