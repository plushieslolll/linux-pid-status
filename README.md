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

## Test

Run `python3 test_cli.py` to check the command line examples.
