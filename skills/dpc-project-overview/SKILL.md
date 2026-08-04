---
name: dpc-project-overview
description: Use when writing an overview of an unfamiliar codebase or software project for an experienced engineer.
---

# Project Overview Template

Use this template to help a reader quickly understand a software project. Adapt it to the project: omit inapplicable sections, combine related sections, and add project-specific structure when it improves clarity.

Start each section with its most important, general conclusion. Add details in later paragraphs or subsections so readers can stop when they have enough context.

# <Project Name>

State the project's purpose, its operating context, and the problem it solves.

## Major Components

Identify the major components and describe each component's role. Treat a component as major when it is independently deployed; in a distributed monorepo, independently built components may also merit separate treatment. Components can use different languages, data models, and architectures, so analyze them independently where relevant.

Checkpoint the scope here. For a project with many major components, first provide a short list and ask which component the reader wants to explore before performing a detailed analysis. This avoids deep analysis of components outside the reader's interest.

## Public Interfaces

Describe how users and administrators consume or operate the project. Cover each distinct interface in a subsection: for example, a library API, HTTP API, command-line interface, dashboard, or configuration interface.

For each interface, explain its intended users, primary operations, and important constraints.

## Actor Model

For this overview, an actor is an independently executing thread or group of threads. List and categorize the actors, then summarize how they work and interact. A simple web application might have one request-handling thread pool; a more complex system might have several concurrent actors that communicate through messages, a database, or shared memory.

Give the most important actors their own subsections. Explain each actor's trigger or schedule, the messages or requests it handles, the output it produces, and the data it reads or writes.

## Data Architecture

Describe where the project keeps data and whether it persists beyond runtime. Cover databases, queues, event logs, file-system storage, and external persistence systems as applicable.

Explain how the data is organized and updated: for example, relational tables, key-value records, ECS, object graphs, or memory arenas. State whether important data is mutable, immutable, or append-only. Identify the major data stores, their most significant data, and whether that data is runtime-only or persisted.

## Internal Communication

When multiple components or actors participate, describe how they communicate and coordinate. Explain how they share data, including message passing, locks, database access, shared memory, and RPCs. Name relevant protocols and serialization formats.

## Runtime Lifecycle

Describe startup, steady-state operation, and shutdown. Explain initialization work such as data loading, migrations, validation, or synchronization with external systems.

Describe how the system operates after initialization, either until it finishes its work or during long-running steady-state operation. State whether it supports graceful shutdown, relies on crash consistency, or takes specific action when termination is requested.

## Security

State the project's high-level security assumptions and trust boundaries. Cover authentication for exposed interfaces, encryption for data or messages, and any cryptography or other security-sensitive mechanisms.
