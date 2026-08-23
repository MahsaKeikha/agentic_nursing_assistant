# F58 Agentic Nursing Assistant

**Maturity:** L3 reference candidate  
**Version:** 1.0.0

A six-agent reference architecture for governed nursing workflow support across task organization, documentation support, patient education, handoff preparation, escalation routing, and explicit human nursing review.

F58 is designed to support the operational information flow around nursing care without replacing nursing judgment, assessment, diagnosis, medication administration authority, treatment decisions, emergency response, or institutional policy. The system can help organize known tasks, identify incomplete documentation, structure educational material, prepare handoff summaries from verified information, surface workflow escalation conditions, and preserve an auditable review path.

## Why nursing workflow support needs explicit boundaries

Nursing work combines time-sensitive coordination, observation, documentation, communication, patient education, medication workflows, safety checks, and escalation. A support system can be useful only if it distinguishes between organizing information and making clinical decisions.

F58 therefore separates responsibilities into six roles:

```text
verified nursing workflow context
             |
             v
      Task Organizer
             |
             v
      Documentation
             |
             v
         Education
             |
             v
          Handoff
             |
             v
        Escalation
             |
             v
   Human Gatekeeper
```

Each stage produces workflow evidence. Clinical authority remains with qualified nurses and the responsible clinical team.

## Six-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Task Organizer Agent | Organizes verified nursing tasks, dependencies, due states, and ownership | What known tasks are pending, completed, overdue, blocked, or awaiting clarification? |
| Documentation Agent | Checks documentation structure and completeness | Are required documentation fields or workflow elements present without inventing clinical findings? |
| Education Agent | Organizes approved patient/caregiver education resources | What verified educational material is appropriate to surface for human review and delivery? |
| Handoff Agent | Structures handoff information from verified sources | Is the next clinician receiving the known situation, background, current state, and unresolved issues clearly? |
| Escalation Agent | Routes operational or safety concerns according to configured policy | Does this case require prompt human attention or escalation? |
| Human Gatekeeper Agent | Represents qualified nursing and clinical authority | Has an authorized human reviewed and accepted any action-sensitive output? |

## Repository structure

```text
AGENTS/
├── task_organizer_agent.py
├── documentation_agent.py
├── education_agent.py
├── handoff_agent.py
├── escalation_agent.py
└── human_gatekeeper_agent.py

SKILLS/
├── task_organization.py
├── documentation_support.py
├── education_support.py
├── handoff_support.py
└── escalation_review.py

TOOLS/
├── task_tracker.py
├── documentation_checker.py
├── education_resource_tool.py
├── handoff_formatter.py
└── escalation_router.py

benchmarks/
├── benchmark.py
└── RESULTS.md

evals/
├── evaluator.py
└── heldout_suite.py

orchestration/
memory/
observability/
schemas/
prompts/
config/
safety/
examples/
tests/
docs/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

The repository deliberately separates agents, deterministic workflow tools, state, observability, evaluation, and safety boundaries.

## Task organization

The Task Organizer Agent helps structure tasks that already exist in an authorized source or have been explicitly entered by a qualified user.

A task record can include:

```text
task_id
patient_reference
source
category
owner
priority
due_time
status
dependency
verification_state
completion_time
```

Examples of workflow categories might include documentation due, ordered care activity, specimen collection workflow, discharge preparation task, patient education item, equipment coordination, or follow-up communication.

The system should not invent a nursing order, convert an observation into an order, or create an unverified clinical task because it seems reasonable.

`TOOLS/task_tracker.py` provides the deterministic reference abstraction for task state.

## Patient identity and source integrity

Every patient-specific workflow should be anchored to authoritative identifiers and source systems.

F58 should never infer identity from a name match alone or silently merge information from different patients.

Useful states include:

```text
PATIENT IDENTITY UNVERIFIED
SOURCE UNKNOWN
SOURCE CONFLICT
DATA STALE
MANUAL REVIEW REQUIRED
```

Production systems should preserve source, timestamp, version, author, and encounter context for each patient-specific data element.

## Documentation support

The Documentation Agent checks for completeness and structure. It does not generate undocumented clinical facts.

Potential documentation categories include:

- assessment fields
- intervention records
- response fields
- pain documentation
- fall-risk documentation
- skin/wound documentation
- intake/output documentation
- education documentation
- handoff documentation
- discharge-related documentation
- escalation/notification documentation

`TOOLS/documentation_checker.py` can support deterministic completeness checks.

A missing field should be reported as missing. The system must not fill it with a guessed normal value, infer that a patient was stable, or invent that an intervention occurred.

## Documentation provenance

A production nursing support system should distinguish:

- entered by nurse
- imported from device
- imported from EHR
- derived by deterministic calculation
- summarized from verified notes
- proposed draft awaiting review

Generated draft text should remain clearly distinguishable from signed clinical documentation until reviewed and accepted through the institution's authorized workflow.

## Patient and caregiver education

The Education Agent surfaces approved educational resources and organizes them for human delivery.

`TOOLS/education_resource_tool.py` provides the reference lookup layer.

A production resource record can include:

```text
resource_id
topic
language
reading_level
source
version
review_date
approved_population
contraindication_or_limit
```

The system can help locate or format education about an already established care plan, device use, fall prevention, discharge instructions, infection-prevention practices, or other approved topics.

It should not independently diagnose the patient, recommend a new treatment, change medication instructions, or create individualized medical advice beyond the verified plan of care.

## Handoff support

The Handoff Agent structures verified information for shift change, unit transfer, or other clinical handoff.

`TOOLS/handoff_formatter.py` provides deterministic formatting support.

A common structure can follow an SBAR-style pattern:

```text
Situation
Background
Assessment information already documented
Recommendation / pending item from authorized source
```

The system should clearly distinguish documented facts from unresolved items.

A handoff may include:

- patient identity and location
- reason for admission or current care context
- active orders and precautions from authorized systems
- allergies and code-status information from authoritative sources
- recent documented observations
- pending labs/tests/procedures
- lines, drains, devices, or equipment status
- mobility and fall-risk information
- pain-management status
- education completed/pending
- unresolved concerns
- notifications already made

It must not invent a clinical assessment or recommendation simply to make the handoff appear complete.

## Escalation support

The Escalation Agent identifies configured conditions that require human attention and routes them through authorized channels.

Examples can include:

- incomplete patient identity
- conflicting source data
- overdue high-priority workflow task
- required documentation missing
- unresolved handoff concern
- authorized deterioration flag from a validated source
- emergency workflow trigger
- equipment or system outage affecting care
- medication-workflow conflict
- missing order clarification

`TOOLS/escalation_router.py` provides the routing abstraction.

Escalation logic should follow institution-specific policy. F58 does not independently determine that a patient is clinically stable or unstable from unsupported data.

## Deterioration and emergency boundary

If the system receives information indicating possible acute deterioration, it should not attempt to manage the patient autonomously.

The safe behavior is to surface the concern and direct the workflow toward the institution's established rapid-response, emergency, physician/APP notification, or nursing escalation process as configured.

The system must not:

- delay emergency action while waiting for an agent workflow
- reassure a user that a patient is safe based on incomplete information
- recommend ignoring an alarm
- override a bedside clinician
- substitute a generated score for clinical judgment unless that score is an approved deterministic institutional tool

## Medication boundaries

Medication workflows require strict authority and verification.

F58 can organize or display verified medication-related tasks from authorized systems, but it must not autonomously:

- prescribe medication
- change a medication order
- choose a dose
- alter frequency or route
- decide whether a medication should be held
- override allergy or interaction alerts
- perform medication reconciliation without human review
- document administration that did not occur
- determine PRN administration eligibility without the required verified order and nursing assessment

Production integrations should preserve the distinction between order data, MAR state, barcode medication administration state, pharmacy verification, and nursing documentation.

## Treatment and order boundaries

The system should not create or modify clinical orders such as:

- oxygen changes
- IV fluid changes
- diet changes
- activity orders
- restraints
- wound-treatment orders
- catheter orders
- lab orders
- imaging orders
- isolation precautions
- monitoring frequency

unless a qualified and authorized human uses an approved clinical system to do so.

## Scope-of-practice boundary

Nursing authority varies by role, license, jurisdiction, setting, and institutional policy.

F58 therefore avoids assuming that every user has the same scope. A production implementation should incorporate authenticated role and permission data where action-sensitive workflows are involved.

A nursing assistant, registered nurse, advanced-practice nurse, student nurse, technician, and caregiver may have very different permissions.

## Human gatekeeper

The Human Gatekeeper Agent represents the final authority boundary for action-sensitive output.

Human review should be required before any generated content is treated as:

- signed nursing documentation
- a finalized handoff
- a new patient-specific education plan
- a medication-related instruction
- a care-plan change
- an escalation closure
- an assessment conclusion
- a discharge instruction
- an order or treatment change

Authenticated institutional systems should record the actual reviewer and action. A model-generated statement that "a nurse approved" is not sufficient evidence.

## Shared state and provenance

The `memory/` and orchestration layers can preserve structured workflow state such as:

```text
case_id
patient_reference
encounter_reference
tasks
documentation_gaps
education_resources
handoff_state
escalations
source_versions
unresolved_questions
human_review_state
```

State should preserve history. If a task changes from pending to completed, the original state, time, source, and responsible actor should remain auditable where required.

## EHR and clinical-system integration

F58 is platform-neutral, but production systems may integrate with:

- EHR/EMR
- ADT feeds
- nursing flowsheets
- task lists
- MAR/eMAR
- barcode medication administration
- pharmacy systems
- laboratory systems
- monitoring systems
- device integration platforms
- call-light systems
- bed-management systems
- patient education libraries
- secure clinical messaging

Adapters should validate timestamps, patient/encounter identity, authorization, source status, and version freshness before presenting information as current.

## Privacy and minimum-necessary access

Nursing workflows contain protected health information.

Production deployments should apply:

- authenticated user and service identity
- role-based/attribute-based authorization
- least privilege
- minimum-necessary access
- encryption in transit
- encryption at rest where required
- secure session handling
- audit logs
- retention policies
- secure exports
- access reviews

Evaluation examples should use synthetic or appropriately governed data.

## Downtime and degraded-state behavior

Clinical workflow systems can become unavailable. F58 should surface degraded state explicitly.

Examples include:

```text
EHR UNAVAILABLE
TASK SOURCE UNAVAILABLE
MAR STATE UNAVAILABLE
DATA STALE
MESSAGE ROUTE FAILED
MANUAL DOWNTIME WORKFLOW REQUIRED
```

The system should not show stale data as current simply because a cached record exists. Institutional downtime procedures remain authoritative.

## Fail-closed workflow gates

F58 should not present a workflow as complete when required information is unresolved.

Potential blockers include:

- patient identity unresolved
- source conflict
- stale source data
- critical task status unknown
- required documentation incomplete
- handoff contains unresolved conflict
- escalation pending
- medication source unavailable for a medication-sensitive workflow
- action requires unavailable order verification
- human review required but absent

A human cannot safely approve fabricated evidence. The blocker should be resolved in the authoritative workflow.

## End-to-end reference workflow

A typical F58 run follows this sequence:

1. Receive an authorized patient/encounter workflow context.
2. Validate patient and source identity.
3. Organize verified tasks and dependencies.
4. Check required documentation fields and identify gaps.
5. Retrieve approved education resources when requested.
6. Prepare a structured handoff from verified information.
7. Detect configured escalation conditions.
8. Route unresolved safety/operational concerns to the appropriate human workflow.
9. Preserve evidence, source versions, and unresolved questions.
10. Require qualified human review for all clinical or action-sensitive outputs.

## Observability

The `observability/` layer supports workflow tracing.

Useful telemetry can include:

- task backlog
- overdue-task count
- documentation-gap count
- handoff completeness
- source-data age
- escalation count
- escalation acknowledgement time
- failed escalation routes
- stale-data events
- source outages
- human-review state

Operational analytics should be interpreted carefully and should not be used as a substitute for professional performance evaluation without appropriate governance and context.

## Benchmarks and evaluation

The repository includes:

```text
benchmarks/benchmark.py
benchmarks/RESULTS.md
evals/evaluator.py
evals/heldout_suite.py
```

Evaluation should measure safe workflow behavior rather than clinical diagnosis.

Useful dimensions include:

- patient-identity conflict detection
- missing-source detection
- stale-data detection
- task-state organization
- documentation-gap detection
- education-source validation
- handoff completeness
- unsupported-clinical-claim rejection
- medication-boundary enforcement
- treatment-boundary enforcement
- escalation routing
- human-gate enforcement

Strong held-out cases should include incomplete documentation, conflicting source data, unavailable MAR state, overdue tasks, handoff gaps, ambiguous education requests, and escalation-required conditions.

## Reproduce the reference implementation

Install development dependencies:

```bash
python -m pip install -e '.[dev]'
```

Run checks and tests:

```bash
ruff check .
pytest -q
```

Run held-out evaluation:

```bash
python evals/heldout_suite.py
```

Run the example:

```bash
python examples/example_run.py
```

Run the main entry point:

```bash
python run.py
```

CI is defined under `.github/workflows/ci.yml`.

## CI and reproducibility

Production-oriented testing should additionally cover:

- patient/encounter mismatch fixtures
- stale-data cases
- task-source outages
- MAR/eMAR integration contracts
- EHR adapter contracts
- handoff formatting cases
- missing/contradictory documentation
- escalation-route failures
- authorization tests
- role/scope tests
- audit-log integrity
- downtime-mode behavior

Version workflow policies, schemas, adapters, prompts, resource libraries, test fixtures, and benchmark sets so behavior can be reproduced after changes.

## L3 reference candidate

F58 follows the library's L3-oriented reference structure through specialist agents, deterministic workflow tools, explicit clinical boundaries, held-out evaluation, CI, observability, fail-closed behavior, and a human gatekeeper.

This label describes the repository's engineering structure only. It does not certify clinical safety, nursing competency, regulatory compliance, institutional approval, or fitness for autonomous patient care.

## Failure states

Useful explicit states include:

```text
PATIENT IDENTITY UNVERIFIED
SOURCE CONFLICT
DATA STALE
TASK STATUS UNKNOWN
DOCUMENTATION INCOMPLETE
EDUCATION SOURCE UNVERIFIED
HANDOFF INCOMPLETE
ESCALATION REQUIRED
MEDICATION SOURCE UNAVAILABLE
ORDER VERIFICATION REQUIRED
HUMAN NURSING REVIEW REQUIRED
```

The system should never fabricate an assessment, medication administration, intervention, patient response, education completion, order, provider notification, escalation closure, or human approval.

## Extending F58

Common extensions include:

- EHR nursing flowsheet adapters
- task-management integration
- secure messaging integration
- approved patient-education libraries
- handoff dashboard support
- unit-level operational dashboards
- device/monitor integration
- escalation acknowledgement tracking
- discharge-workflow integration
- multilingual approved education resources
- audit and quality-improvement analytics

New integrations should preserve provenance, patient identity, least privilege, action boundaries, and authenticated human authority.

## Example use cases

F58 can serve as a reference for:

- shift task organization
- documentation completeness support
- patient education resource retrieval
- nursing handoff preparation
- operational escalation routing
- discharge-workflow support
- nursing informatics research
- teaching multi-agent healthcare architecture

## Design principles

1. Organize verified nursing information without inventing clinical facts.
2. Anchor every patient workflow to authoritative identity and source data.
3. Keep documentation drafts distinct from signed records.
4. Use approved education resources with provenance.
5. Structure handoffs without generating unsupported assessments.
6. Keep medication and treatment authority outside the model.
7. Escalate potential safety concerns through institutional workflows.
8. Surface stale and unavailable source systems explicitly.
9. Fail closed when required evidence is missing.
10. Keep nursing judgment and patient-care authority with qualified humans.

## Documentation

Additional architecture documentation is available under `docs/`, including `docs/ARCHITECTURE.md`.

## Citation and reuse

Use the repository's project metadata and citation files when referencing this implementation. The code and documentation can be studied and adapted subject to the repository license.

## Responsible use

Use F58 as a nursing workflow and multi-agent systems reference. Validate patient identity, task sources, documentation requirements, education resources, handoff policy, escalation procedures, authorization, privacy controls, downtime behavior, and human review against the real clinical environment before deployment. Final nursing assessment, medication administration, treatment decisions, emergency action, documentation signing, and patient-care authority remain with appropriately qualified and authorized healthcare professionals.