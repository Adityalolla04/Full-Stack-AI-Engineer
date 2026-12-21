# DRY KISS YAGNI

[Back to LLD](../README.md) · [Runnable example](dry_kiss_yagni.py)

## Concept

DRY, KISS, and YAGNI address different sources of design friction. DRY says that one piece of knowledge should have a clear source of truth; it does not mean every similar-looking line must share a helper. KISS favors the simplest design that meets the real constraints. YAGNI postpones capabilities that have no current requirement or evidence of need.

## When it helps

Use DRY when the same business rule is copied and can drift independently. Use KISS when abstractions or configuration obscure a small, stable problem. Use YAGNI when a design is accumulating speculative extension points. The principles are especially useful in review: ask whether duplication represents shared knowledge or merely coincidental similarity.

## Design decisions and trade-offs

Centralize a rule when its meaning and change owner are genuinely shared. Keep separate implementations when their policies are likely to diverge or belong to different domains. A little duplication can make behavior clearer; premature generalization can encode the wrong common model. Prefer a small explicit interface over a generic framework built for imagined future cases.

## Failure modes

Blindly eliminating duplication can couple unrelated features and make a change affect surprising callers. Excessive simplicity can omit necessary validation or error handling. Premature generality adds concepts and tests before there is a second real use case. Conversely, repeated copies of one policy can drift and create inconsistent outcomes.

## Example: enrollment validation

Three enrollment endpoints independently enforce the same rule that a learner cannot enroll twice in one course. That rule should live in one domain operation or shared policy, so a change is applied consistently. Email and course-access workflows may look structurally similar but have different retry and authorization semantics, so forcing them into one generic workflow engine would be premature.

## Practice prompts

Find one duplicated rule worth centralizing and one apparent similarity that should remain separate in a study tracker. What concrete requirement would justify adding a configurable workflow abstraction?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/dry). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
