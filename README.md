port-scanner

A CLI port scanner for checking open TCP ports on a target host using concurrent socket connections via ThreadPoolExecutor. It supports scanning specific comma-separated ports or port ranges, with customizable thread count and socket timeout. Provides real-time feedback on open ports, host resolution, and solid error handling for production CLI use.

## Installation

```bash
git clone <repository-url>
cd port-scanner
```

No external dependencies required (uses Python standard library only). Run directly with Python 3.

## Usage

Run from the project root:

```bash
python src/main.py --help
```

Scan localhost ports 1-1024 with default threads:

```bash
python src/main.py localhost --start-port 1 --end-port 1024
```

Scan specific ports on example.com with 50 threads:

```bash
python src/main.py example.com --ports 80,443,8080 --threads 50
```

Options:
- `host`: Target host (IP or hostname)
- `--ports`: Comma-separated list of ports (e.g., '80,443,8080')
- `--start-port` / `--end-port`: Port range (1-65535)
- `--threads`: Number of threads (default: 100)
- `--timeout`: Socket timeout in seconds (default: 1.0)

Note: Specify either `--ports` or both `--start-port`/`--end-port`.

## Features

- Concurrent TCP port scanning with configurable ThreadPoolExecutor
- Flexible input: comma-separated ports or inclusive port ranges
- Real-time printing of open ports during scan
- Automatic host IP resolution with error handling
- Sorted summary of open ports at end
- Customizable threads and per-port timeout

## Dependencies

Python standard library only:
- `argparse`
- `socket`
- `concurrent.futures`

## Tests

No tests implemented.

## License

MIT