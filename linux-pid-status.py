#!/usr/bin/env python3
"""Summarize process identity and memory from Linux proc status"""
import sys
import argparse
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--example',action='store_true')
args = p.parse_args()
rows = ['Name: demo','Threads: 2','VmRSS: 4096 kB'] if args.example else sys.stdin
for line in rows:
    key, sep, value = line.partition(':')
    if sep and key in ('Name','Pid','PPid','State','VmRSS','VmSwap','Threads','Cpus_allowed_list'):
        print(key, value.strip())
