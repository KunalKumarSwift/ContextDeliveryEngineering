# ADR-0001: Adopt context-driven engineering for mobile

- Status: proposed
- Date: 2026-12-20
- Deciders: <eng manager>, <architects>, <tech leads>

## Context
iOS, Android, BFF and QA each interpret requirements separately. AI coding tools make this worse when they lack shared, explicit context.

## Decision
Keep a shared `mobile-context` repo as the source of truth: org rules, per-team agent files, and one folder per feature with spec, OpenAPI contract, acceptance criteria, analytics and edge cases. Enforce completeness and freshness in CI.

## Alternatives considered
- Keep requirements in tickets and wikis only.
- Per-team context with no shared feature folder.

## Consequences
- Upfront writing effort per feature.
- Fewer cross-platform differences and contract surprises.
- Context needs owners and regular review.
- Pilot on one feature first, then expand.
