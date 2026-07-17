---
name: linked-specs-bootstrapping
description: Adopt Linked Specs in an existing project by surveying its architecture and major components, creating an initial coherent record set, and adding the project instruction. Use when introducing the convention to a project.
user-invocable: true
---

# Bootstrapping Linked Specs

This skill extends `linked-specs` and `linked-specs-updating` with a project-wide migration process. Bootstrapping establishes a useful baseline, not an exhaustive transcription of the repository.

## Survey and initial records

Survey the project structure, major components, existing specs and documentation, and representative code and tests. Identify the important architecture, decisions, requirements, cohesive behavior, and subjects covered by any applicable additional skills that describe non-standard record types, separating project-wide knowledge from component-local knowledge.

Create a small initial set of records describing the current intended system:

- a project-root `ARCH-<project-name>` overview of the major components and their relationships
- component `ARCH-*` records where independently useful
- only the `DESIGN-*`, `REQ-*`, and `SPEC-*` records needed to capture important knowledge found during the survey
- only the non-standard records called for by applicable additional skills

Reuse existing records where appropriate. Preserve useful documentation with a distinct purpose rather than mechanically converting or deleting it. Resolve clear contradictions, but request clarification instead of inventing intent or decision authority. If the project is already undergoing a deliberate gradual change, use the optional `## Status` sections defined by `linked-specs-updating` to record known current deviations rather than pretending the migration is complete.

Do not copy secrets, personal data, or unnecessarily sensitive operational details into records.

## Delegation

When delegation is available, prefer assigning each major component's survey and initial local records to a separate agent.

Keep the project-wide overview and final integration under one coordinating agent. The coordinator reconciles cross-component boundaries, flows, IDs, links, duplicated knowledge, and conflicting conclusions.

## Project instruction

Add the adoption instruction to the project-root `AGENTS.md`, creating the file when necessary:

```md
This project uses the Linked Specs convention; consult the `linked-specs`
skill before working with specs or governed code.
```

Finish with a `linked-specs-review` pass. For a project too large to cover safely in one change, establish the project overview and highest-value component records first, then propose the remainder as follow-up work.
