# Library adoption and micro-frontend decisions

## ARCH-A · Ask only what could change the answer
Read manifests, lockfiles, deployment config, current routes and release history. If the answer is absent, ask which teams must ship and roll back independently, what is public or personalized, and what hosting constraints are fixed. Skip questions irrelevant to this choice.

| Observed problem | Smallest candidate | Escalation test |
|---|---|---|
| Tangled imports within one release | Feature modules and public exports | Do dependency checks remove unwanted coupling? |
| Shared UI across deployed apps | Versioned component package | Can consumers upgrade independently? |
| Slow CI | Profile builds, narrow affected tasks | Does the critical path still block releases? |
| Two teams require independent route releases | Route-level apps with a common navigation contract | Is same-page runtime composition actually required? |
| Independently owned widgets must deploy on the same page | Pilot runtime integration in one low-risk surface | Prove isolation, fallback and compatibility before expanding |

## ARCH-B · Worked choice
Three developers own a private CRM, its API and weekly release. Keep one modular application. Split reports by route and reuse the installed table abstraction if it meets keyboard and pagination needs. Revisit distribution only if independent ownership and release contention emerge. For runtime composition, test old shell/new remote and the reverse, missing remote, incompatible versions, expired session, shared styles, navigation, duplicated dependencies, observability and rollback. Treat separately loaded code in the same page as trusted code.

## ARCH-C · Adopt a library
Write a one-line requirement the installed stack fails. Compare a native implementation, current dependency and one maintained candidate on the same vertical slice. Check direct and transitive client cost, license, version compatibility, security maintenance, accessibility, server rendering and removal effort. Reject any candidate violating a hard constraint, regardless of a weighted score. Record the selection, rejected option, verification and trigger to reconsider.
