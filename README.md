# linux-pid-status

Summarize process identity and memory from Linux proc status.

Redirect /proc/PID/status into the script without --example. Shows only selected fields without enumerating other processes.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-pid-status.py --example
```

```text
Name demo
Threads 2
VmRSS 4096 kB
```

## JSON Lines

Write process fields and identity columns as newline-delimited JSON for use in scripts. The default text output stays unchanged. With --ids the ID fields include real, effective, saved and filesystem IDs.

```sh
python3 linux-pid-status.py --jsonl --example
```

First output record

```json
{"field": "Name", "value": "demo"}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
