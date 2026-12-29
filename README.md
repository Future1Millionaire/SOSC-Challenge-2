# IssueLens

**Understand the issue. Start contributing.**

IssueLens is a web application that helps beginners understand GitHub
issues and take their first steps towards contributing to open source.

## Problem Statement

When beginners try to contribute to open source, one of the difficulties
they face is understanding GitHub issues.

An issue may contain unfamiliar technical terms, confusing descriptions
or references to technologies they haven't worked with before. Even after
reading the issue, they might still be unsure about what needs to be done
or where to start.

## How IssueLens Helps

IssueLens allows users to paste a GitHub issue URL and receive a
beginner-friendly breakdown of the issue.

It provides:

- A simplified explanation of the issue.
- Technical terms with their meanings.
- Skills required to work on the issue.
- An interactive checklist of suggested starting steps.

The goal is to help beginners understand the problem and explore
possible approaches while encouraging them to work on the solution
themselves.

## Screenshots

### Homepage

![IssueLens Homepage](screenshots/homepage.png)

### Simplified GitHub Issue

![IssueLens Results](screenshots/res1.png)

![IssueLens Results continued](screenshots/res2.png)

## Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| Issue Retrieval | GitHub REST API |
| AI Integration | Google Gemini API |
| Data Validation | Pydantic |
| API Testing | Postman |

## How It Works

1. The user enters a public GitHub issue URL.
2. The backend validates the URL and retrieves the issue details using
   the GitHub REST API.
3. The issue title, description, labels and state are sent to Gemini.
4. Gemini generates a structured, beginner-friendly explanation.
5. The frontend displays the results in separate sections along with
   an interactive checklist.

## Prerequisites

- Python 3.10 or above
- Git
- A Google Gemini API key
- An active internet connection
- A web browser

## Installation and Setup

The following commands are for Windows PowerShell.

### 1. Clone the repository

```bash
git clone https://github.com/Future1Millionaire/SOSC-Challenge-2.git
cd SOSC-Challenge-2
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install the dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Generate an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a file named `.env` inside the `backend` directory.

Add the following line:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual API key.

Keep the API key private. The `.env` file is excluded from Git
through `.gitignore`.

### 6. Start the backend

Run the following command from the project root:

```bash
python -m uvicorn backend.main:app --reload
```

The backend will run at:

http://127.0.0.1:8000

The interactive API documentation is available at:

http://127.0.0.1:8000/docs

### 7. Start the frontend

Open another terminal in the project root and run:

```bash
python -m http.server 5500 --directory frontend
```

Open the following URL in your browser:

http://127.0.0.1:5500

Keep both terminals running while using the application.

## Example Usage

Paste the following GitHub issue URL into the input field:

```text
https://github.com/Future1Millionaire/Docunest/issues/2
```

Click **Simplify Issue** and wait for the response.

The application will display the simplified explanation, technical
terms, required skills and suggested starting steps.

## AI Integration

IssueLens uses the Google Gemini API to analyse GitHub issue details
and generate structured explanations.

The response is validated using Pydantic before being sent to the
frontend.

The AI is instructed to guide beginners without directly solving
the issue or inventing missing information.

## Error Handling

The application handles situations such as:

- Invalid GitHub issue URLs.
- Invalid issue numbers.
- Issues that cannot be found.
- GitHub API rate limits and request timeouts.
- Gemini API failures.
- Backend connection failures.

## Limitations

- Currently supports publicly accessible GitHub issues.
- Requires an internet connection and a Gemini API key.
- Response time may vary depending on API availability.
- AI-generated explanations may occasionally be inaccurate.
- Checklist progress is reset when the page is refreshed or new
  results are generated.

## Author

Vandith P Kottary

[GitHub](https://github.com/Future1Millionaire)