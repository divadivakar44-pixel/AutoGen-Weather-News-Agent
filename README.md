
# AutoGen Weather News Agent

## Project Overview

An AI-powered Weather News Agent built using the
AutoGen framework.

The application accepts a city name, searches for
weather-related news using DuckDuckGo, and uses an
AI agent to summarize the results into exactly
three short lines.

## Features

- AutoGen AssistantAgent
- DuckDuckGo news search
- Search tool with type hints and docstring
- Automatic tool calling
- AI reflection on search results
- City input from the user
- Three-line summary
- Environment-variable API key management

## Technologies

- Python
- AutoGen
- OpenAI
- DuckDuckGo Search (ddgs)
- python-dotenv

## Project Structure

```text
AutoGen-Weather-News-Agent/
│
├── weather_news.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
└── screenshots/
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate it

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

### 6. Run the application

```bash
python weather_news.py
```

Enter a city name when prompted.

## Workflow

1. User enters a city.
2. AutoGen agent receives the request.
3. Agent invokes the DuckDuckGo search tool.
4. The search tool retrieves recent weather news.
5. AutoGen reflects on the tool results.
6. Agent produces exactly three short lines.

## Security

Never upload your `.env` file or API key.

The `.env` file is excluded using `.gitignore`.

## Author

Diwakar V
