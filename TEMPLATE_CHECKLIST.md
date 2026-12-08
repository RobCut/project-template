# Checklist when creating a repo from this template

Delete this file from the new repo when every item is done.

1. Name the repo with the area prefix (`vd-`, `ctl-`, `ml-`, `cae-`, `mbd-`); do not keep `project-template`.
2. Rename `src/package_name/` and replace `package-name` / `package_name` in `pyproject.toml`, `environment.yml`, `tests/` and the README badge.
3. Update `LICENSE` if needed.
4. Fill `DATA.md` (mandatory, even just "no external data").
5. Write the **Limitations** section of the README (mandatory).
6. If the project depends on vehkit, add it to `pyproject.toml`.
7. Remove `.gitkeep` from folders you fill; delete folders you do not use.
8. Check the badge URL in the README and that CI is green.

Data policy: the repo never contains data files. `.gitignore` blocks `data/`, `*.mat`, `*.tdx` and `*.tir`
(synthetic `.tir` fixtures are allowed only in `tests/fixtures/`).
