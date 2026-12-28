import requests
from urllib.parse import urlparse


def is_valid_github_url(url):
    parsed_url = urlparse(url)
    parts = parsed_url.path.rstrip('/').split('/')

    return (
        parsed_url.scheme == 'https'
        and parsed_url.netloc == 'github.com'
        and len(parts) == 5
        and bool(parts[1])
        and bool(parts[2])
        and parts[3] == 'issues'
        and bool(parts[4])
    )


def is_valid_issue_number(issue_number):
    return (
        issue_number.isascii()
        and issue_number.isdigit()
        and issue_number.lstrip('0') != ''
    )


def convert_to_rest_api_url(github_url):
    if not is_valid_github_url(github_url):
        raise ValueError("Invalid GitHub issue URL")

    parsed_url = urlparse(github_url)
    parts = parsed_url.path.rstrip('/').split('/')

    owner = parts[1]
    repo = parts[2]
    issue_number = parts[4]

    if not is_valid_issue_number(issue_number):
        raise ValueError("Invalid issue number")

    rest_api_url = (
        f'https://api.github.com/repos/{owner}/{repo}'
        f'/issues/{issue_number}'
    )

    return rest_api_url


def fetch_issue_details(issue_url):
    try:
        rest_api_url = convert_to_rest_api_url(issue_url)

        headers = {
            'Accept': 'application/vnd.github+json'
        }

        response = requests.get(
            rest_api_url,
            headers=headers,
            timeout=5
        )

        response.raise_for_status()

        issue_data = response.json()

        # Extract only the required details
        return {
            "title": issue_data["title"],
            "description": issue_data.get("body") or "",
            "state": issue_data["state"],
            "labels": [
                label["name"]
                for label in issue_data.get("labels", [])
            ]
        }

    except requests.exceptions.Timeout:
        return {"error": "Request timed out"}

    except requests.exceptions.ConnectionError:
        return {"error": "Unable to connect to GitHub"}

    except requests.exceptions.HTTPError as e:
        status_code = e.response.status_code

        if status_code == 404:
            return {"error": "Issue not found"}

        elif status_code == 403:
            return {"error": "Access forbidden or rate limit exceeded"}

        elif status_code == 410:
            return {"error": "Resource no longer available"}

        elif status_code == 429:
            return {"error": "Too many requests. Try again later"}

        else:
            return {"error": f"HTTP Error: {status_code}"}

    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    except ValueError as e:
        return {"error": str(e)}


# Example usage
if __name__ == '__main__':
    issue_url = 'https://github.com/Future1Millionaire/Docunest/issues/1'  # Replace with a valid GitHub issue URL

    issue_details = fetch_issue_details(issue_url)

    print(issue_details)
