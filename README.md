# Google Workspace Antigravity

This project is a Python-based utility for interacting with the Gmail API. It provides modules to authenticate using Google OAuth, fetch unread emails from your inbox, and draft replies programmatically.

## Project Structure

The project is structured as follows:

```
google_workspace_antigravity/
├── .venv/                  # Virtual environment
├── gmail_agent/            # Core module for Gmail interactions
│   ├── Inbox_Summary/      # Directory where email text summaries are saved
│   ├── auth.py             # Handles Google OAuth2 authentication flow
│   ├── gmail_tools.py      # Core functions for Gmail API (fetching, drafting, etc.)
│   └── read_my_emails.py   # Script to fetch unread emails and save a local text summary
├── README.md               # Project documentation (this file)
├── credentials.json        # Google OAuth 2.0 Credentials (must be downloaded manually)
├── main.py                 # Placeholder main entry point
├── pyproject.toml          # Project metadata and dependencies definitions
├── token.json              # Saved OAuth2 token (generated after first authentication)
└── uv.lock                 # Lockfile for fast and reproducible dependency management using uv
```

## Development Prerequisites

Before running any scripts, ensure you have the following installed and configured:

1. **Python Runtime**: Python 3.14 or newer.
2. **Package Manager**: This project uses `uv` for dependency management (as indicated by `uv.lock` and `pyproject.toml`).
3. **Google Cloud Setup**:
    - You must have a Google Cloud Project with the **Gmail API** enabled.
    - Set up the OAuth consent screen.
    - Create **OAuth 2.0 Client IDs** (Application type: Desktop).
    - Download the JSON credentials file, rename it to `credentials.json`, and place it in the root directory of this project.

### Installing Dependencies

If you are using `uv`, you can install dependencies and build the virtual environment with:
```bash
uv sync
```

Alternatively, you can install the dependencies using `pip`:
```bash
pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

## Execution Workflow

All scripts should generally be executed from the root of the project to ensure relative paths for `credentials.json` and `token.json` resolve correctly.

### 1. Initial Authentication
Before you can fetch emails, you need to authenticate your Google account and generate the `token.json` file. Ensure `credentials.json` is present in the root directory, then run:

```bash
python gmail_agent/auth.py
```
A browser window will open prompting you to log in to your Google Account and grant permissions. Upon success, `token.json` will be saved.

### 2. Testing Gmail API Connectivity
You can verify that the Gmail API is fetching data correctly by running the tools script directly. This will print the latest unread emails to your console:

```bash
python gmail_agent/gmail_tools.py
```

### 3. Generating an Inbox Summary
To retrieve your latest unread emails and save their contents to a neat text file summary, run:

```bash
python gmail_agent/read_my_emails.py
```
This script will create a formatted text file at `gmail_agent/Inbox_Summary/summary.txt` containing the sender, subject, and plain text body of up to 20 recent unread emails.

## Core Features

- **OAuth 2.0 Integration**: Secure login flow using `google-auth-oauthlib`.
- **Intelligent Email Parsing**: Correctly parses plain text out of `multipart/alternative` email payloads and decodes `base64url` formats.
- **Draft Replies**: Includes utilities (e.g., `draft_reply` in `gmail_tools.py`) to programmatically draft replies in an existing thread and save them to your Drafts folder without automatically sending them.
