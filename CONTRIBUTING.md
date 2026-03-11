# Contributing

Thank you for your interest in contributing to MCP Chat!

## How to Contribute

1. **Fork the repository** on GitHub
2. **Create a feature branch** from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes** and test them
4. **Commit your changes** with a clear message:
   ```bash
   git commit -m "Add: description of your changes"
   ```
5. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```
6. **Create a Pull Request** on GitHub

## Development Setup

1. Clone your fork:
   ```bash
   git clone https://github.com/samuelcotinguiba/mcp-file-chat
   cd mcp-file-chat
   ```

2. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install in development mode:
   ```bash
   pip install -e .
   ```

4. Set up your environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Write tests for new features

## Reporting Issues

If you find a bug or have a suggestion, please open an issue on GitHub with:
- A clear description of the problem
- Steps to reproduce (if applicable)
- Your environment details (Python version, OS)

## Questions?

Feel free to open an issue for questions or start a discussion.