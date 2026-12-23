# Modern Python: standards and version-aware engineering

Apply for Python tasks. Python PEPs describe proposals, design decisions, and standards; they are not all simultaneously normative or implemented. Use a current runtime's language/library documentation and applicable specifications over stale examples or historical PEP wording.

## Live authority and selection

- [PEP index (PEP 0)](https://peps.python.org/pep-0000/) and [machine-readable PEP metadata](https://peps.python.org/api/peps.json): find relevant proposals and their statuses, version, replacements and dependencies.
- [PEP 1](https://peps.python.org/pep-0001/): understand proposal types/statuses. Use Active guidance where applicable; Final standards implemented in the target release; Accepted only after verifying implementation/runtime support; Provisional only if explicitly appropriate and compatible. Treat drafts, deferred, rejected, withdrawn and superseded documents as non-default or historical; consult replacements.
- [Supported Python versions](https://devguide.python.org/versions/) and [PEP 602](https://peps.python.org/pep-0602/): check bugfix, security and EOL phases. Python does not designate a separate official LTS branch in this lifecycle; select a compatible stable maintenance branch with adequate runway, not alpha/beta/RC or unsupported versions.
- [Current Python docs](https://docs.python.org/3/), [What's New](https://docs.python.org/3/whatsnew/index.html): select the documentation for the actual target minor version and check implementation, removals and porting guidance. Consult [Typing Specification](https://typing.python.org/en/latest/spec/) and [PyPA specifications](https://packaging.python.org/en/latest/specifications/) for current typing/packaging details. Consult official framework and library docs for installed versions.

When implementing a version-sensitive feature or upgrading, inspect `requires-python`, `.python-version`, Docker/base image, CI matrix, lockfile and production runtimes. Verify syntax and library capabilities against the minimum supported version, not only the interpreter running locally. Check dependency wheels, native extensions, platform and typing-tool support before raising it. Record consequential compatibility choices. If current authoritative information is unavailable, say what could not be verified; do not assume proposals are released.

## Core PEP families (lookup map, not an exhaustive checklist)

| Topic | References and use |
|---|---|
| Readability and convention | PEP 8 (style), PEP 20 (Zen), PEP 257 (docstrings); use local formatter and existing consistent conventions |
| Core typing | PEP 484, 526 (annotations); PEP 544 (protocols), 585 (built-in generics), 589 (TypedDict), 604 (unions), 655 (optional keys), 673 (Self), 695 (type parameter syntax), 698 (override), 742 (TypeIs); check current typing spec and target support |
| Data models | PEP 557 (dataclasses), 681 (dataclass transforms); use project validation models for external schemas |
| Async and resources | PEP 492 (native coroutines), 525 (async generators), 654 (exception groups); check asyncio task/cancellation semantics for target version |
| Annotation semantics | PEP 649 and 749 (deferred evaluation in 3.14); avoid assuming old PEP 563 behavior or reading private annotation internals |
| Concurrency | PEP 703 (optional GIL), 779 (supported free-threaded builds); verify build mode, library compatibility and concurrency safety; do not assume every Python runtime is GIL-free |
| Packaging | PEPs 440, 508, 517, 518, 621, 660, 668, 735, 751; follow current PyPA specifications and the project's actual package/build/lock tooling |
| Compatibility and releases | PEP 387, 602 and the target release schedule (e.g. 745 for 3.14, 790 for 3.15); use current version status and porting docs |

## Idiomatic choices with version gates

- On supported versions favor built-in generics (`list[str]`, `dict[str, int]`, 3.9+), union types (`str | None`, 3.10+), and modern standard-library APIs when their target versions and evaluation contexts support them. Use explicit `collections.abc` abstract interfaces only when the contract benefits.
- Use `Self` (3.11+), type parameters (`def first[T](...)`, 3.12+), `@override` (3.12+) or `TypeIs` (3.13+) only when they clarify a genuine type contract. Backport eligible typing constructs through already-approved typing_extensions where justified; a runtime library cannot backport new grammar.
- For Python 3.14+, check deferred annotations and `annotationlib`/documented typing introspection; avoid private `typing` internals. For 3.15+, consult What's New and its linked PEPs before choosing newly available APIs (e.g. immutable mappings, sentinels or profiling tooling); prefer established idioms when novelty adds churn without benefit.
- Use a precise return annotation and meaningful data model. Pydantic/dataclasses/TypedDict are not interchangeable: validate I/O with the project's actual validation library, use dataclasses for internal state, TypedDict for statically typed dictionary shapes.
- Prefer `pathlib`, `datetime` with explicit timezone policy, `decimal.Decimal` for exact monetary arithmetic, `enum`, context managers, `itertools`, `collections`, `functools`, and documented built-ins as appropriate. Never imply a decorator or compact syntax automatically speeds code. Profile expensive paths.
- Use named module loggers, parameterized messages, narrow exceptions, `raise ... from ...` when translating errors, cleanup via context managers, and bounded concurrency. Avoid `print` for application telemetry; CLI output is a separate concern.
- Do not introduce lazy imports, free threading, multiprocessing, async, decorators, metaclasses, inheritance or new packaging tools solely because they are modern. Check semantics, workload, startup/latency and maintenance.

## Verification

Use the repository's existing environment and tooling (e.g. Ruff/Black, mypy/Pyright, pytest/unittest and lockfile). Apply incremental strict typing to affected code; for new projects configure strict checks from the start. Run compile/import tests, formatter/lint, type checks, regression and appropriate integration tests against supported runtime versions. Confirm version-specific syntax parses and dependencies install across the declared support matrix. Avoid unsupported compatibility claims and unrequested tool migrations.
