#!/usr/bin/env python3
"""Summarize process identity and memory from Linux proc status"""
import json
import sys
import argparse
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--example',action='store_true')
p.add_argument('--ids', action='store_true',
               help='Show real, effective, saved and filesystem user and group IDs')
p.add_argument('--jsonl', action='store_true', help='Write one JSON object per result')
args = p.parse_args()
rows = ['Name: demo','Threads: 2','VmRSS: 4096 kB'] if args.example else sys.stdin
for line in rows:
    key, sep, value = line.partition(':')
    if args.ids and sep and key in ('Uid', 'Gid'):
        ids = value.split()
        if len(ids) != 4 or not all(item.isdecimal() for item in ids):
            p.error(f'Expected four numeric values for {key}')
        if args.jsonl:
            print(json.dumps({
                'field': key,
                'real': int(ids[0]),
                'effective': int(ids[1]),
                'saved': int(ids[2]),
                'fs': int(ids[3]),
            }, allow_nan=False))
        else:
            print(key, f'real={ids[0]} effective={ids[1]} saved={ids[2]} fs={ids[3]}')
    if sep and key in ('Name','Pid','PPid','State','VmRSS','VmSwap','Threads','Cpus_allowed_list'):
        if args.jsonl:
            print(json.dumps({
                'field': key,
                'value': value.strip(),
            }, allow_nan=False))
        else:
            print(key, value.strip())
