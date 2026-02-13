import subprocess
import os

def run_git_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    print(f"$ {command}")
    if result.stdout:
        print(result.stdout)
    if result.stderr and result.returncode != 0:
        print(result.stderr)
    return result

def create_branch(branch_name):
    run_git_command(f"git branch {branch_name}")
    print(f"Branch '{branch_name}' created\n")

def switch_branch(branch_name):
    run_git_command(f"git checkout {branch_name}")
    print(f"Switched to branch '{branch_name}'\n")

def create_and_switch_branch(branch_name):
    run_git_command(f"git checkout -b {branch_name}")
    print(f"Created and switched to branch '{branch_name}'\n")

def list_branches():
    print("Available branches:")
    run_git_command("git branch")
    print()

def merge_branch(branch_name):
    run_git_command(f"git merge {branch_name}")
    print(f"Merged branch '{branch_name}'\n")

def delete_branch(branch_name):
    run_git_command(f"git branch -d {branch_name}")
    print(f"Deleted branch '{branch_name}'\n")

def add_and_commit(files, message):
    run_git_command(f"git add {files}")
    run_git_command(f'git commit -m "{message}"')
    print(f"Committed: {message}\n")

def show_log():
    run_git_command("git log --oneline --graph --all --decorate")

def push_branch(branch_name):
    run_git_command(f"git push -u origin {branch_name}")

os.chdir("automation_test")

print("="*60)
print("GIT BRANCHING AND MERGING DEMO")
print("="*60 + "\n")

list_branches()

create_and_switch_branch("feature-login")

with open("login.py", "w") as f:
    f.write("def login(username, password):\n    return True\n")
add_and_commit("login.py", "Add login feature")

push_branch("feature-login")

switch_branch("main")

create_and_switch_branch("feature-dashboard")

with open("dashboard.py", "w") as f:
    f.write("def show_dashboard():\n    print('Dashboard')\n")
add_and_commit("dashboard.py", "Add dashboard feature")

push_branch("feature-dashboard")

switch_branch("main")

print("="*60)
print("MERGING BRANCHES INTO MAIN")
print("="*60 + "\n")

merge_branch("feature-login")
merge_branch("feature-dashboard")

push_branch("main")

print("="*60)
print("DELETING MERGED BRANCHES")
print("="*60 + "\n")

delete_branch("feature-login")
delete_branch("feature-dashboard")

run_git_command("git push origin --delete feature-login")
run_git_command("git push origin --delete feature-dashboard")

print("="*60)
print("FINAL BRANCH LIST")
print("="*60 + "\n")
list_branches()

print("="*60)
print("COMMIT HISTORY WITH BRANCHES")
print("="*60 + "\n")
show_log()