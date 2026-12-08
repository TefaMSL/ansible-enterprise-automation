#!/usr/bin/env python3
"""
preflight_check.py — Concurrent TCP Reachability Preflight for Ansible Runs.

Verifies SSH (22), WinRM (5985/5986), or custom management ports across all
hosts in a CMDB CSV before launching an Ansible playbook, avoiding slow timeouts.
"""

from __future__ import annotations

import argparse
import csv
import json
import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


def probe_tcp(host: str, ip: str, port: int, timeout: float, dry_run: bool) -> dict:
    start = time.monotonic()
    if dry_run:
        return {"hostname": host, "ip": ip, "port": port, "reachable": True, "latency_ms": 0.0, "mode": "dry-run"}
    try:
        with socket.create_connection((ip, port), timeout=timeout):
            return {
                "hostname": host,
                "ip": ip,
                "port": port,
                "reachable": True,
                "latency_ms": round((time.monotonic() - start) * 1000, 1),
            }
    except OSError as exc:
        return {
            "hostname": host,
            "ip": ip,
            "port": port,
            "reachable": False,
            "error": str(exc),
            "latency_ms": round((time.monotonic() - start) * 1000, 1),
        }


def run_preflight(csv_path: Path, timeout: float, workers: int, dry_run: bool) -> list[dict]:
    with csv_path.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    results: list[dict] = []
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        futs = [
            pool.submit(probe_tcp, r["hostname"].strip(), r["ip"].strip(), int(r.get("port", 22) or 22), timeout, dry_run)
            for r in rows
        ]
        for fut in as_completed(futs):
            results.append(fut.result())
    return sorted(results, key=lambda x: x["hostname"])


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Check TCP reachability before running Ansible.")
    p.add_argument("--csv", type=Path, default=Path("inventory/cmdb.example.csv"))
    p.add_argument("--timeout", type=float, default=3.0)
    p.add_argument("--workers", type=int, default=16)
    p.add_argument("--dry-run", action="store_true", help="Skip network sockets and return simulated results")
    args = p.parse_args(argv)

    results = run_preflight(args.csv, args.timeout, args.workers, args.dry_run)
    print(json.dumps(results, indent=2))
    return 0 if all(r["reachable"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
