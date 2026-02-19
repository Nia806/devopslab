import subprocess
import os
import shutil

def run_git_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    print(f"$ {command}")
    if result.stdout:
        print(result.stdout)
    if result.stderr and result.returncode != 0:
        print(result.stderr)
    return result

def print_section(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70 + "\n")

def setup_contributor(name, email):
    run_git_command(f"git config user.name '{name}'")
    run_git_command(f"git config user.email '{email}'")
    print(f"Contributor set: {name} <{email}>\n")

def create_file(filename, content):
    with open(filename, 'w') as f:
        f.write(content)
    print(f"Created file: {filename}\n")

def modify_file(filename, content):
    with open(filename, 'w') as f:
        f.write(content)
    print(f"Modified file: {filename}\n")

def add_and_commit(message):
    run_git_command("git add .")
    run_git_command(f'git commit -m "{message}"')

def show_file_content(filename):
    print(f"\nContent of {filename}:")
    print("-" * 50)
    with open(filename, 'r') as f:
        print(f.read())
    print("-" * 50 + "\n")

def resolve_conflict(filename, resolved_content):
    with open(filename, 'w') as f:
        f.write(resolved_content)
    print(f"Conflict resolved in: {filename}\n")

os.chdir("automation_test")

print_section("SIMULATING MULTIPLE CONTRIBUTORS")

print_section("CONTRIBUTOR 1: Nia - Working on feature-nia branch")

setup_contributor("Nia", "nia@example.com")

run_git_command("git checkout -b feature-nia")

create_file("shared_file.txt", "Line 1: Original content\nLine 2: Original content\nLine 3: Original content\n")
add_and_commit("Nia: Add shared_file.txt")

modify_file("shared_file.txt", "Line 1: Nia's update\nLine 2: Original content\nLine 3: Nia added this line\n")
add_and_commit("Nia: Update shared_file.txt")

print_section("CONTRIBUTOR 2: Sia - Working on feature-sia branch")

run_git_command("git checkout main")

setup_contributor("Sia", "sia@example.com")

run_git_command("git checkout -b feature-sia")

run_git_command("git checkout main")
run_git_command("git checkout feature-sia shared_file.txt 2>/dev/null || echo ''")

create_file("shared_file.txt", "Line 1: Original content\nLine 2: Original content\nLine 3: Original content\n")

modify_file("shared_file.txt", "Line 1: Sia's different update\nLine 2: Sia modified this\nLine 3: Original content\n")
add_and_commit("Sia: Update shared_file.txt")

print_section("MERGING NIA'S BRANCH INTO MAIN")

run_git_command("git checkout main")
setup_contributor("Ria", "ria@example.com")
run_git_command("git merge feature-nia")

print_section("ATTEMPTING TO MERGE SIA'S BRANCH - CONFLICT EXPECTED")

result = run_git_command("git merge feature-sia")

if result.returncode != 0:
    print("\n⚠ MERGE CONFLICT DETECTED!\n")
    
    conflict_status = run_git_command("git status")
    
    print("\nConflicting file content:")
    show_file_content("shared_file.txt")
    
    print_section("RESOLVING MERGE CONFLICT BY RIA")
    
    resolved_content = """Line 1: Merged content from Nia and Sia
Line 2: Sia modified this
Line 3: Nia added this line
"""
    
    resolve_conflict("shared_file.txt", resolved_content)
    
    print("Resolved content:")
    show_file_content("shared_file.txt")
    
    add_and_commit("Ria: Resolve merge conflict between Nia and Sia")
    
    print("✓ Merge conflict resolved successfully by Ria!\n")
else:
    print("✓ No conflicts - merge completed successfully\n")

print_section("FINAL COMMIT HISTORY")
run_git_command("git log --oneline --graph --all --decorate")

print_section("FINAL FILE CONTENT")
show_file_content("shared_file.txt")

print_section("CLEANUP BRANCHES")
run_git_command("git branch -d feature-nia")
run_git_command("git branch -d feature-sia")

print_section("SIMULATION COMPLETE")
print("Simulated contributors: Nia, Sia, Ria")
print("Created merge conflict")
print("Resolved merge conflict")
print("All changes merged into main branch")