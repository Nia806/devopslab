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

def create_file(filename, content):
    with open(filename, 'w') as f:
        f.write(content)
    print(f"File '{filename}' created\n")

def modify_file(filename, content):
    with open(filename, 'a') as f:
        f.write(content)
    print(f"File '{filename}' modified\n")

os.chdir("automation_test")

print("="*70)
print("GIT BRANCHING AND MERGING - B1 AND B2 BRANCHES")
print("="*70 + "\n")

list_branches()

print("="*70)
print("CREATING AND WORKING ON BRANCH B1")
print("="*70 + "\n")

create_and_switch_branch("b1")

create_file("feature1.py", "def feature1():\n    print('Feature 1 implementation')\n    return True\n")
add_and_commit("feature1.py", "Add feature1.py in b1")

modify_file("README.md", "\n## Branch B1 Changes\n- Added feature1.py\n")
add_and_commit("README.md", "Update README in b1")

print("="*70)
print("CREATING AND WORKING ON BRANCH B2")
print("="*70 + "\n")

switch_branch("main")

create_and_switch_branch("b2")

create_file("feature2.py", "def feature2():\n    print('Feature 2 implementation')\n    return True\n")
add_and_commit("feature2.py", "Add feature2.py in b2")

modify_file("config.py", "\nFEATURE_2_ENABLED = True\n")
add_and_commit("config.py", "Update config.py in b2")

print("="*70)
print("CURRENT BRANCHES")
print("="*70 + "\n")
list_branches()

print("="*70)
print("MERGING B1 INTO MAIN")
print("="*70 + "\n")

switch_branch("main")
merge_branch("b1")

print("="*70)
print("MERGING B2 INTO MAIN")
print("="*70 + "\n")

merge_branch("b2")

print("="*70)
print("FINAL COMMIT HISTORY")
print("="*70 + "\n")
show_log()

print("\n" + "="*70)
print("BRANCHES AFTER MERGING")
print("="*70 + "\n")
list_branches()

print("="*70)
print("BRANCHING AND MERGING COMPLETE")
print("="*70)
print("- Created branch b1 with feature1.py")
print("- Created branch b2 with feature2.py")
print("- Merged both branches into main")
print("="*70 + "\n")