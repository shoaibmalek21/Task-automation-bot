import requests
from apscheduler.schedulers.background import BackgroundScheduler
import time
import openai
from tenacity import retry, stop_after_attempt, wait_exponential


# Talking to APIs
def get_github_issues(repo, token):
    url = f"https://api.github.com/repos/{repo}/issues"
    headers = {"Authorization": f"token {token}"}
    r = requests.get(url, headers=headers)
    return [issue["title"] for issue in r.json() if "pull_request" not in issue]

# Scheduling Recurring Jobs with APScheduler
def daily_summary():
    issues = get_github_issues("myorg/project", "TOKEN")
    print(f"Open issues: {len(issues)}")

# scheduler = BackgroundScheduler()
# scheduler.add_job(daily_summary, 'interval', hours=24)
# scheduler.start()

# while True:
#     time.sleep(2)


def parse_command(text):
    prompt = f"Convert this command to JSON: '{text}'"

    '''
        e.g,    “Show me pending reviews on the main repository.”
                “Close issues labeled ‘shoaibmalek21’.”
    '''
    r = openai.ChatCompletion.create(
        model="gpt-4-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return r.choices[0].message.content


# Error Handling and Self-Healing
@retry(stop=stop_after_attempt(3), wait=wait_exponential())
def safe_api_call(func, *args):
    return func(*args)


# The Human Interface Layer
from rich.console import Console
console = Console()

def print_summary(summary):
    console.rule("[bold cyan]Daily Report[/bold cyan]")
    for line in summary:
        console.print(f"• {line}")