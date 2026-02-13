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

def init_git_repo(repo_name):
    os.makedirs(repo_name, exist_ok=True)
    os.chdir(repo_name)
    run_git_command("git init")
    run_git_command("git branch -M main")
    run_git_command("git config user.name 'Nia806'")
    run_git_command("git config user.email 'nihalikarajsharma@gmail.com'")
    print(f"\nRepository '{repo_name}' initialized successfully\n")

def create_file(filename, content):
    with open(filename, 'w') as f:
        f.write(content)
    print(f"File '{filename}' created\n")

def add_files(files=".", message=""):
    run_git_command(f"git add {files}")
    if message:
        print(f"{message}\n")

def commit(message):
    run_git_command(f'git commit -m "{message}"')
    print(f"Committed: {message}\n")

def show_status():
    run_git_command("git status")

def show_log():
    run_git_command("git log --oneline")

def push_to_remote(remote_url, branch="main"):
    run_git_command("git remote remove origin")  # Remove if exists
    run_git_command(f"git remote add origin {remote_url}")
    run_git_command(f"git push -u origin {branch}")

repo_name = "automation_test"
init_git_repo(repo_name)

create_file("README.md", "# My Project\nThis is a sample project")
add_files("README.md", "Added README.md")
commit("Initial commit: Add README")

create_file("app.py", "print('Hello World')")
create_file("config.py", "DEBUG = True")
add_files(".", "Added application files")
commit("Add application files")

with open("app.py", "a") as f:
    f.write("\nprint('Updated')")
add_files("app.py", "Modified app.py")
commit("Update app.py with new functionality")

push_to_remote("https://github.com/Nia806/automation_test", "main")

print("\n" + "="*60)
print("REPOSITORY STATUS")
print("="*60 + "\n")
show_status()

print("\n" + "="*60)
print("COMMIT HISTORY")
print("="*60 + "\n")
show_log()