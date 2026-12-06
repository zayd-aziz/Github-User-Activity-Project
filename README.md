GitHub User Activity

A simple command line tool that fetches a GitHub user's recent public activity and prints it in the terminal.

Built as a solution to the GitHub User Activity project on roadmap.sh.

Requirements
Python 3.8 or newer
No external libraries; it uses only the Python standard library
Installation

Clone the repository and move into it:

git clone https://github.com/<your-username>/github-activity.git
cd github-activity
Usage
python3 github_activity.py <username>

Example:

python3 github_activity.py kamranahmedse

Sample output:

- Pushed commits to kamranahmedse/developer-roadmap
- Starred someuser/some-repo
- Opened or updated an issue in kamranahmedse/developer-roadmap
- Forked someuser/another-repo
How it works
Reads the username from the command line arguments.
Requests https://api.github.com/users/<username>/events from the GitHub API.
Parses the JSON response into a list of events.
Turns each event into one readable line based on its type.
Supported event types
Event	Output
PushEvent	Pushed commits to <repo>
WatchEvent	Starred <repo>
ForkEvent	Forked <repo>
CreateEvent	Created a branch or tag in <repo>
PullRequestEvent	Opened or updated a pull request in <repo>
IssuesEvent	Opened or updated an issue in <repo>
Anything else	<EventType> in <repo>
Error handling
No username given: prints a usage message.
User not found (404): prints that the user was not found.
Rate limit reached (403): prints a message asking you to try again later.
No internet connection: prints that GitHub could not be reached.
No recent activity: prints that no recent activity was found.
Notes
The GitHub API returns public events only, up to 30 of the most recent.
Requests are unauthenticated, so GitHub limits them to 60 per hour per IP address.
