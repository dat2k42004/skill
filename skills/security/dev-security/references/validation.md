# Validate at backend boundaries

- Define allowed fields per operation. Validate structure, types, lengths, sizes, counts, ranges, format and business invariants before effects. Handle missing, null, duplicate or unexpected fields according to the contract.
- Bind only writable fields. Derive protected attributes such as owner, role and tenant from trusted state. Validate messages, files and partner responses before use as well as HTTP inputs.
- Use the same normalized representation for validation and downstream interpretation. Return safe field errors. Check valid boundaries and rejected inputs with unchanged protected state. Validation alone never grants access.
