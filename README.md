# Eye of Zeus

Eye of Zeus is a deliberately small Codex skill for product and software work. It replaces heavyweight orchestration with one conventional chain:

**Market → Requirements → UX → TDD → Code → Manual QA**

It can audit an existing product, find missing features and bugs, critique UI from small inconsistencies to full redesigns, propose evidence-backed refactors, or implement the next valuable slice.

## Principles

- Scale engineering to the product's real maturity and exposure.
- Ask users about product and UX, not implementation mechanics.
- Use current local browser evidence for visual products.
- Use `DESIGN.md` and installed taste skills when UI is in scope.
- Keep documentation to `PRODUCT.md`, `DESIGN.md`, and one short plan.
- Do not add orchestration state, leases, thread logging, or approval machinery.

## Install

```bash
npx skills add luizguilherme5/eye-of-zeus --skill eye-of-zeus -g -y
```

Invoke it in Codex with `$eye-of-zeus` or ask Codex to use Eye of Zeus.

## Repository

The installable skill is in [`skills/eye-of-zeus`](skills/eye-of-zeus). The repository is also packaged as a Codex plugin through [`.codex-plugin/plugin.json`](.codex-plugin/plugin.json).

## License

MIT
