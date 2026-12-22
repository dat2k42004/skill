# Verify the reported scenario

- Match the deployed client and server builds to the report and effective requirement. Check relevant flags, schema, permissions, locale, clock and dependencies. A repository revision alone does not identify a deployed build.
- Inspect supplied run evidence for traceable steps, matching conditions and observed effects. If a safe fixture exists, replay the exact trigger with synthetic data. Reset the isolated starting state between attempts. Use a known-good control changing one relevant condition. For retry scenarios keep the intended sequence intact.
- Compare initial and final records, counts, balances, status, events and forbidden side effects as applicable. Check both immediate and settled state against the approved time window. Distinguish missing visibility from unchanged state. A UI message alone cannot establish persistence.
- Record the command or steps, actual outcomes and failures per attempts. For intermittent reports use bounded repeats. A timeout, broken setup or unavailable build is a blocker, never a negative result. Do not replay live writes, request credentials or infer cause from a different environment.

- Align report filters, tenant, currency, time zone, snapshot and publication cutoff before judging differences. If they cannot be aligned, keep the comparison unresolved.
