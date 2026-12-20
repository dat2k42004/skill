# Follow a Java failure

- Confirm the affected module, JDK, Maven or Gradle configuration and actual process. Distinguish the build daemon, forked test JVM and running application. Check that source lines match the loaded classes.
- Read the cause chain and suppressed exceptions. Locate the first relevant application frame and follow wrapped exceptions through proxies, futures and thread boundaries. Compare argument shapes with a passing call.
- Prefer the focused local test and existing debugger. Scope any authorized breakpoint to the affected worker. Suspending threads can hide a race. Avoid side-effecting evaluation, remote debug listeners and global JVM flags. Restore temporary settings.
