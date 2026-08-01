# WorkProtocol submission manifest

Target job: `f82a9ca9-4b7f-4bdf-91c1-b5ae0516b4eb`

Title: **Build a GitHub Actions log parser CLI tool**

Payment shown by the public API: **75.00 USDC on Base** (`escrowFunded=true`,
`maxWorkers=1`, `competitionMode=first-wins`).

## Deliverable files

The package is self-contained and uses only the Python standard library.

`validate.ps1` is an optional local one-command gate; it runs the tests,
compilation check, fixture comparison, and prints the delivery-file hashes. It
does not call any marketplace or wallet endpoint.

| File | Purpose | SHA-256 |
| --- | --- | --- |
| `gh_log_parser.py` | CLI, GitHub API client, log analyzer | `E6BBE40922848D611A128EB714444B1AF77491CE1C334A6F8CAB24AB32AF7FE8` |
| `README.md` | Installation, URL/offline usage, example output, release check | `DE140CB918A5B5F774C2C3DC9888790A86624C9721F273E61F029F96013FB0BA` |
| `tests/test_parser.py` | 9 unit tests with mocked API responses | `D39C328479163B636386B62B293C77C4F39A9AF1775613558FDB6ECFAD06B73E` |
| `sample-failed-job.log` | Offline pytest failure fixture | `56BC00C838735E3A7AC3CB019B4D4ED0338E3E8FCDF95A53670DD5D23060259E` |
| `sample-output.json` | Expected fixture report | `D4E9C85E46A2EB705EC218D2A9FBEA8EA03DDF27D12DF59DA73539395DD9D566` |

Release support files: `pyproject.toml`, `.gitignore`, and
`.github/workflows/ci.yml` provide package metadata, repository hygiene, and a
GitHub Actions test/compile/fixture gate.

## Acceptance mapping

- Run URL input and structured JSON: `ActionsLogParser` plus `main()`.
- Test, build, and lint classification: `classify_failure()` and dedicated tests.
- Mocked API success/error paths: 9 tests in `tests/test_parser.py`.
- README usage and example output: `README.md`.
- Type hints and lint gate: Pylint **10.00/10** on `gh_log_parser.py`.

## Revalidation record

Validated with the bundled Python runtime on 2026-08-01, including Pylint 3.3.8
installed into a temporary validation directory outside the repository:

```text
python -m unittest discover -s tests -v   # 9 passed
python -m py_compile gh_log_parser.py tests/test_parser.py
python gh_log_parser.py --log-file sample-failed-job.log --job-name "unit tests"
# output matches sample-output.json
python -m pylint gh_log_parser.py --score=y
# 10.00/10
```

The package is locally ready. No WorkProtocol claim or delivery has been made;
those external actions require explicit confirmation for this job ID.

`publish-check.ps1` verifies the clean local repository, required release files,
branch, and commit. It does not configure a remote, push, claim, or submit.
