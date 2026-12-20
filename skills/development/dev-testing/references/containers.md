# Java Testcontainers

- Confirm the project's managed Testcontainers, JUnit, database driver and module versions. Match imports and APIs to those versions. Check local and CI runtime access and approved images. Do not install, pull images or upgrade dependencies implicitly.
- Use an approved pinned image matching the target engine and major version, readiness checks and mapped host and ports. Keep credentials disposable and isolate data per test even with a shared container. Ensure teardown on failure.
- If unavailable, use an authorized equivalent disposable service or report the integration gap. A substitute engine cannot establish target-specific locking or rollback.
