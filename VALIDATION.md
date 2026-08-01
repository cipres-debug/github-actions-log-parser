# Validation record

Validated with the bundled Python 3.12 runtime on 2026-08-01. Pylint 3.3.8 was
installed into a temporary validation directory outside the repository:

- `python -m unittest discover -s tests -v` → 9 tests passed.
- `python -m py_compile gh_log_parser.py tests/test_parser.py` → passed.
- `python gh_log_parser.py --log-file sample-failed-job.log --job-name "unit tests"` → matches `sample-output.json`.
- Pylint 3.3.8 on `gh_log_parser.py` → `10.00/10`.

SHA-256:

| File | SHA-256 |
| --- | --- |
| `gh_log_parser.py` | `E6BBE40922848D611A128EB714444B1AF77491CE1C334A6F8CAB24AB32AF7FE8` |
| `README.md` | `DE140CB918A5B5F774C2C3DC9888790A86624C9721F273E61F029F96013FB0BA` |
| `tests/test_parser.py` | `D39C328479163B636386B62B293C77C4F39A9AF1775613558FDB6ECFAD06B73E` |
| `sample-failed-job.log` | `56BC00C838735E3A7AC3CB019B4D4ED0338E3E8FCDF95A53670DD5D23060259E` |
| `sample-output.json` | `D4E9C85E46A2EB705EC218D2A9FBEA8EA03DDF27D12DF59DA73539395DD9D566` |

The external WorkProtocol job `f82a9ca9-4b7f-4bdf-91c1-b5ae0516b4eb` is still
public, open, escrow-funded at USDC 75, and configured with `maxWorkers=1`.
Its only visible claim is rejected. This package is prepared but has not been
claimed or delivered.
