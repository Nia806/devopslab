from git import Repo
from collections import defaultdict

repo = Repo(".")

commits = list(repo.iter_commits())

author_commits = defaultdict(int)
file_changes = defaultdict(int)

for commit in commits:
    author_commits[commit.author.name] += 1
    for file in commit.stats.files:
        file_changes[file] += 1

print("=== Versioning Report ===\n")

print("Commits per Author:")
for author, count in author_commits.items():
    print(f"{author}: {count}")

print("\nFile Change Frequency:")
for file, count in file_changes.items():
    print(f"{file}: {count}")

print(f"\nTotal Commits: {len(commits)}")