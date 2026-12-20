# Design one module around a responsibility

- Name the capability, invariant, owner, private data and explicit non-goals. Group rules that change together. Trace a representative caller through the current boundary.
- Define the smallest useful public interface. Include inputs, result, errors, authorization, ordering, side effects and retry expectations. Show what the caller no longer needs to know.
- Draw allowed import direction separately from runtime calls. Identify prohibited dependencies, direct writes into other owners' data and cycles. Show where an approved interface or adapter resolves a concrete problem.
- Compare one change before and after by callers touched, test setup and knowledge duplicated. Specify a public behavior test and a dependency check. Avoid new pass-through layers unless required by the project.
