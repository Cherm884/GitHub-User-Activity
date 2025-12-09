import sys
import json
import urllib.request
import urllib.error


def fetch_github_activity(username):
    url = f"https://api.github.com/users/{username}/events"
    try:
        with urllib.request.urlopen(url) as response:
            if response.status != 200:
                print(f"Error: Received status code {response.status}")
                return None
            data = response.read()
            events = json.loads(data)
            return events
            
    except urllib.error.HTTPError as e:
        print(f"http Error: {e.code} - {e.reason}")
    except urllib.error.URLError as e:
        print(f"URL Error: {e.reason}")
    except json.JSONDecodeError:
        print("Error: Failed to parse JSON response.")

def display_events(events):
    if not events:
        print("No events to display.")
        return
    for event in events:
        type = event.get('type', 'unknown')
        repo = event.get('repo', {}).get('name', 'unknown')

        if type == 'PushEvent':
            commit_count =  len(event.get('payload', {}).get('commits', []))
            print(f"pushed {commit_count} commits to {repo}")

        elif type == 'WatchEvent':
            print(f"stared {repo}")

        elif type == 'IssueCommentEvent':
            print(f"commented on an issue in {repo}")

        elif type == 'IssuesEvent':
            print(f"opened a new issue in {repo}")

        elif type == 'PullRequestEvent':
            action = event.get('payload', {}).get('action', 'performed an action on')
            print(f"{action} a pull request in {repo}")

        else:
            print(f"performed {type} on {repo}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python github_activity.py <github_username>")
        return 
    
    username = sys.argv[1]
    events = fetch_github_activity(username)
    display_events(events)

if __name__ == "__main__":
    main()

    



