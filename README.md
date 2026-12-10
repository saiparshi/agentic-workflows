# Agentic Workflows

This repository is a workspace for building, testing, and documenting agentic AI workflows in VS Code.

## How to Work Locally

### 1. Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/saiparshi/agentic-workflows.git
cd agentic-workflows
```

### 2. Set Up a Virtual Environment

It is recommended to use a virtual environment for Python-based workflows:

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Project Dependencies

Install dependencies when they are added to a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

For `PromptShootout.py`, create a `.env` file in the repository root and add your OpenRouter API key:

```bash
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

`config.py` loads the key from `.env` and provides it to `PromptShootout.py`. It also accepts `OPENROUTER_API_KEY` set directly in the process environment.

The `.env` file is excluded by `.gitignore` and should not be committed. Never add API keys or credentials directly to source files.

### 5. Run a Workflow

Run Python workflow scripts from the repository root:

```bash
python path/to/workflow.py
```

Replace `path/to/workflow.py` with the script you want to execute.