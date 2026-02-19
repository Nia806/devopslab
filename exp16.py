import subprocess
import os

def run_git_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result

def print_section(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70 + "\n")

def git_pull(branch="main"):
    print_section("GIT PULL")
    result = run_git_command(f"git pull origin {branch}")
    print(f"$ git pull origin {branch}")
    print(result.stdout)
    if result.returncode == 0:
        print("✓ Pull successful")
    else:
        print("✗ Pull failed")
        print(result.stderr)
    return result.returncode == 0

def git_status():
    print_section("GIT STATUS")
    result = run_git_command("git status")
    print(result.stdout)
    
    status_output = result.stdout
    
    if "nothing to commit" in status_output:
        print("✓ Working directory clean")
    elif "Changes not staged" in status_output:
        print("⚠ Unstaged changes detected")
    elif "Changes to be committed" in status_output:
        print("⚠ Staged changes detected")
    elif "Untracked files" in status_output:
        print("⚠ Untracked files detected")

def check_uncommitted_changes():
    print_section("UNCOMMITTED CHANGES")
    result = run_git_command("git diff --name-only")
    
    if result.stdout.strip():
        print("Modified files (unstaged):")
        for file in result.stdout.strip().split('\n'):
            print(f"  - {file}")
    else:
        print("✓ No unstaged changes")

def check_staged_changes():
    print_section("STAGED CHANGES")
    result = run_git_command("git diff --cached --name-only")
    
    if result.stdout.strip():
        print("Staged files:")
        for file in result.stdout.strip().split('\n'):
            print(f"  - {file}")
    else:
        print("✓ No staged changes")

def verify_commits(count=5):
    print_section(f"RECENT COMMITS (Last {count})")
    result = run_git_command(f"git log -{count} --pretty=format:'%h|%an|%ad|%s' --date=short")
    
    if result.stdout.strip():
        commits = result.stdout.strip().split('\n')
        for i, commit in enumerate(commits, 1):
            hash, author, date, message = commit.split('|')
            print(f"{i}. [{hash}] {date} - {author}")
            print(f"   {message}\n")
    else:
        print("✗ No commits found")

def check_remote_sync():
    print_section("REMOTE SYNC CHECK")
    
    run_git_command("git fetch origin")
    
    behind = run_git_command("git rev-list HEAD..origin/main --count")
    ahead = run_git_command("git rev-list origin/main..HEAD --count")
    
    behind_count = behind.stdout.strip()
    ahead_count = ahead.stdout.strip()
    
    if behind_count == "0" and ahead_count == "0":
        print("✓ Local branch is in sync with remote")
    else:
        if behind_count != "0":
            print(f"⚠ Behind remote by {behind_count} commits")
        if ahead_count != "0":
            print(f"⚠ Ahead of remote by {ahead_count} commits")

os.chdir("automation_test")

print_section("AUTOMATED GIT OPERATIONS")

git_pull()

git_status()

check_uncommitted_changes()

check_staged_changes()

verify_commits(5)

check_remote_sync()

print("\n" + "=" * 70)
print("AUTOMATION COMPLETE")
print("=" * 70 + "\n")