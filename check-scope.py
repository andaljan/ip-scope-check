#!/usr/bin/env python3
"""
Check if an IP is in scope, based on a file with one subnet or IP per line.

'#' starts a comment. Invalid lines are skipped with a warning.
Exit status: 0 = in scope, 1 = not in scope, 2 = error.
"""

import argparse
import sys
from ipaddress import ip_address, ip_network


def find_match(ip, scope_file):
    """Return the first scope entry containing ip, or None."""
    match = None
    with open(scope_file, encoding="utf-8-sig") as f:
        for line_number, line in enumerate(f, 1):
            entry = line.split("#")[0].strip()
            if not entry:
                continue
            try:
                network = ip_network(entry)
            except ValueError as e:
                print(f"Warning: skipping line {line_number}: {e}", file=sys.stderr)
                continue
            if match is None and ip in network:
                match = network
    return match


def main():
    parser = argparse.ArgumentParser(description="Check if an IP address is in scope.")
    parser.add_argument("ip", type=ip_address, help="IP address to check")
    parser.add_argument("scope_file", help="file of in-scope subnets/IPs, one per line")
    args = parser.parse_args()

    try:
        match = find_match(args.ip, args.scope_file)
    except (OSError, UnicodeDecodeError) as e:
        parser.error(f"cannot read {args.scope_file}: {e}")

    if match is None:
        print(f"{args.ip} is NOT in-scope! 👎")
        return 1

    print(f"{args.ip} is in-scope (matched {match}). 👍")
    return 0


if __name__ == "__main__":
    sys.exit(main())

