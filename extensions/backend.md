# API and persistence changes

Use only for affected service or database paths.

- Compare the existing contract, handlers and consumers for required fields, nullability, error mapping, compatibility and pagination. Check authorization at the resource boundary and test cross-owner denial with unchanged state.
- Follow transaction boundaries, retries and uniqueness constraints. Test duplicate requests and partial failure against an isolated store. Check affected query counts and plans before suggesting an index.
- For schema changes, identify old and new readers, backfill order, lock impact, verification queries and a restore or forward-repair path. Use the project's migration runner on disposable data only when authorized. Do not infer permission to change live schemas.
