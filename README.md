# Check Scope

Quickly check whether an IP address is in scope for a pentest, based on a file of in-scope subnets and IPs.

## Requirements

- Python 3.7+ (no other dependencies)
- A text file of in-scope IPs and/or CIDRs, one per line, e.g. `scope.txt`

## Usage

1. Clone this repo.
2. Run the script:

   ```
   python3 check_scope.py <IP> <SCOPE_FILE>
   ```

For example, if `scope.txt` contains `10.0.0.0/24`:

```
$ python3 check_scope.py 10.0.0.9 scope.txt
10.0.0.9 is in-scope (matched 10.0.0.0/24). 👍

$ python3 check_scope.py 10.0.1.9 scope.txt
10.0.1.9 is NOT in-scope! 👎
```

## Tip: run it from anywhere

On Linux or macOS, copy the script into `/usr/local/bin` and make it executable:

```
sudo cp check_scope.py /usr/local/bin/check-scope
sudo chmod 755 /usr/local/bin/check-scope
```

Then run it from any directory:

```
check-scope 10.0.0.9 scope.txt
```

## Use in scripts

The exit status is `0` for in scope, `1` for not in scope and `2` for an error, so you can chain commands:

```
check-scope 10.0.0.9 scope.txt && nmap 10.0.0.9
```

## Notes

- The script only knows what is in the scope file. Remove any excluded IPs/subnets from the file first, or they will show as in scope.
- CIDRs must start at the network address: `10.0.5.0/24`, not `10.0.5.7/24`.
- Invalid lines are skipped with a warning. Fix them before relying on a "NOT in-scope" result.
- Anything after a `#` is treated as a comment.
