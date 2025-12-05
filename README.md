  # Timber

  A smart log parser and analyzer for developers.

  Timber helps you quickly understand what's happening in your log files by parsing, analyzing, and summarizing log
  data.

  ## Features

  - Parse text-based log files
  - Count log levels (ERROR, WARN, INFO)
  - Case-insensitive matching
  - Simple CLI interface
  - Fast and lightweight

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd timber

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -e .
```

## Usage

### Basic Usage

Count log levels in a file:

```bash
timber examples/sample.log
```

Output:
```
Log level summary for examples/sample.log:
 ERROR: 2
 WARN: 1
 INFO: 3
```

### Get Help

```bash
timber --help
```

## Development

### Setup

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install in development mode with dev dependencies:
   ```bash
   pip install -e ".[dev]"
   ```

### Running Tests

Run all tests:
```bash
pytest
```

Run tests with coverage:
```bash
pytest --cov=timber
```

### Project Structure

```
timber/
├── src/timber/          # Main package
│   ├── __init__.py
│   ├── cli.py          # Command-line interface
│   └── parser.py       # Log parsing logic
├── tests/              # Test files
├── examples/           # Sample log files
├── ROADMAP.md          # Project roadmap
└── README.md
```

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned features and development milestones.

## Contributing

Contributions are welcome! This project is in early development.

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT

