import requests

def get_github_issues(repo, token):
    url = f"https://api.github.com/repos/{repo}/issues"
    headers = {"Authorization": f"token {token}"}
    r = requests.get(url, headers=headers)
    return [issue["title"] for issue in r.json() if "pull_request" not in issue]
