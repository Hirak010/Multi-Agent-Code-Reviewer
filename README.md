# Smart Code Review Pipeline - Parallel Multi-Agent System

**Advanced Code Review System**: An automated code review system using **LangGraph Multi-Agent Orchestration** + **Gemini 2.0 Flash** + **GitHub API** + **Gmail** for comprehensive Python code analysis with specialized agents working in parallel.

## Project Overview

This system leverages multiple specialized AI agents working in parallel to analyze and evaluate Python code. It analyzes both GitHub pull requests and local Python files, providing comprehensive feedback on security vulnerabilities, code quality, test coverage, documentation, and AI-powered suggestions.

### Key Features:

- **True Parallel Execution**: Agents run simultaneously for maximum efficiency using LangGraph.
- **GitHub Integration**: Real PR analysis via GitHub API.
- **Static Analysis**: PyLint code quality scoring and complexity analysis.
- **Test Coverage**: Coverage analysis and missing test identification.
- **AI Code Review**: Gemini 2.0 Flash intelligent analysis with cross-agent context.
- **Email Reports**: Comprehensive notification and reporting system.

## Multi-Agent Architecture

The system employs 5 specialized agents:

1. **Security Analysis Agent**: Vulnerability detection and security scoring.
2. **Quality Analysis Agent**: PyLint + complexity metrics + code smells.
3. **Coverage Analysis Agent**: Test coverage + missing test identification.
4. **AI Review Agent**: Gemini 2.0 Flash with cross-agent context.
5. **Documentation Agent**: Docstring coverage + API documentation analysis.

## Project Structure

The project has been refactored to a modular structure:

```
Multi-Agent-Code-Review-Pipeline-LangGraph-Refactor/
├── config/                        # Configuration files
│   ├── settings.py                # Settings management
│   └── thresholds.py              # Quality thresholds
├── src/
│   └── my_agent/                  # Main package
│       ├── agents/                # Specialized agent implementations
│       ├── nodes/                 # Graph nodes (decision_maker, report_generator, etc.)
│       ├── subgraphs/             # Subgraph definitions (review_workflow)
│       ├── prompts/               # AI prompts
│       ├── tools/                 # External services (GitHub, Gemini, Email)
│       ├── utils/                 # Utility functions
│       ├── graph.py               # Main graph definition
│       ├── main.py                # Application entry point
│       └── state.py               # State management
├── evals/                         # Evaluation scripts
├── logs/                          # Log files
├── main.py                        # Wrapper entry point
├── pyproject.toml                 # Project configuration and dependencies
├── Dockerfile                     # Container configuration
├── langgraph.json                 # LangGraph configuration
├── requirements.txt               # Python dependencies
└── .env                           # Environment configuration
```

## Getting Started

### Prerequisites
- Python 3.9+
- GitHub account and personal access token
- Google AI Studio account and API key
- Gmail account with app password

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Multi-Agent-Code-Review-Pipeline-LangGraph-Refactor
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # OR
   pip install .
   ```

3. **Configure Environment**
   Create a `.env` file in the root directory with your credentials:

   ```env
   # GitHub API Configuration
   GITHUB_TOKEN=your_github_token_here
   GITHUB_API_URL=https://api.github.com

   # Email Configuration
   EMAIL_FROM=your-email@gmail.com
   EMAIL_PASSWORD=your-app-password-here
   EMAIL_TO=recipient@gmail.com
   SMTP_SERVER=smtp.gmail.com
   SMTP_PORT=587

   # Gemini AI Configuration
   GEMINI_API_KEY=your_gemini_api_key_here
   GEMINI_MODEL=gemini-2.0-flash

   # Quality Thresholds
   PYLINT_THRESHOLD=7.0
   COVERAGE_THRESHOLD=80.0
   AI_CONFIDENCE_THRESHOLD=0.8
   SECURITY_THRESHOLD=8.0
   DOCUMENTATION_THRESHOLD=70.0

   # Logging Configuration
   LOG_LEVEL=INFO
   LOG_FILE=logs/code_review.log
   ```

### Running the Application

The application can be run using the `main.py` wrapper script:

- **Run Demo Scenarios**:
  ```bash
  python main.py demo
  ```

- **Review Local Files**:
  ```bash
  python main.py files path/to/file1.py path/to/file2.py
  ```

- **Review GitHub PR**:
  ```bash
  python main.py pr https://github.com/user/repo 123
  ```

- **View Help**:
  ```bash
  python main.py --help
  ```

## Testing

Run the test suite to verify the installation:

```bash
python tests.py
```

## Architecture Details

See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed system design documentation.

## License

[License Name]