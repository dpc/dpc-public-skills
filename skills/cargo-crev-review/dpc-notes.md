# dpc notes

The independent review-agent workflow is intentional. One agent should review only one dependency/crate version so the scope stays manageable and the review remains careful.

When multiple crate reviews are requested, the requested agent should coordinate and assign each crate to a separate fresh-context review agent.

The `SKILL.md` should describe this generically as review agents or fresh-context agents, not as a Tau-specific mechanism.
