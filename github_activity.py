import sys
import json
import urllib.request
import urllib.error


def fetch_events(username):
    url = f"https://api.github.com/users/{username}/events"
    with urllib.request.urlopen(url) as response:
        text = response.read().decode()
    return json.loads(text)


def format_event(event):
    event_type = event["type"]
    repo = event["repo"]["name"]

    if event_type == "PushEvent":
        return f"Pushed commits to {repo}"
    elif event_type == "WatchEvent":
        return f"Starred {repo}"
    elif event_type == "ForkEvent":
        return f"Forked {repo}"
    elif event_type == "CreateEvent":
        return f"Created a branch or tag in {repo}"
    elif event_type == "PullRequestEvent":
        return f"Opened or updated a pull request in {repo}"
    elif event_type == "IssuesEvent":
        return f"Opened or updated an issue in {repo}"
    else:
        return f"{event_type} in {repo}"


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 github_activity.py <username>")
        sys.exit(1)

    username = sys.argv[1]

    try:
        events = fetch_events(username)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            print(f"User '{username}' not found.")
        elif error.code == 403:
            print("GitHub rate limit reached. Try again later.")
        else:
            print(f"GitHub returned an error: {error.code}")
        sys.exit(1)
    except urllib.error.URLError:
        print("Could not reach GitHub. Check your internet connection.")
        sys.exit(1)

    if not events:
        print(f"No recent activity found for {username}.")
        return

    for event in events:
        print("- " + format_event(event))


if __name__ == "__main__":
    main()
