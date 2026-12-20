# Keep SQL structure separate from values

- Use driver parameters or supported ORM bindings for each dynamic value, including filters, lists and values recovered from storage. Check any raw SQL, native queries, query builders and dynamic statements in routines.
- Map selectable columns, operators and ordering directions to fixed application-owned choices. Reject unsupported options. Avoid string interpolation, concatenation and manual escaping of data into SQL.
- Check the resulting query shape and parameter bindings on synthetic inputs. Include empty lists and optional filters. Confirm that all branches keep required ownership predicates and return the intended rows. Avoid recording sensitive bind values.
