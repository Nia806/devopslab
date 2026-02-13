import subprocess
import os
from collections import defaultdict
from datetime import datetime

def run_git_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout.strip()

def get_commit_history():
    command = 'git log --pretty=format:"%H|%an|%ae|%ad|%s" --date=iso'
    output = run_git_command(command)
    
    commits = []
    for line in output.split('\n'):
        if line:
            parts = line.split('|')
            if len(parts) == 5:
                hash, author, email, date, message = parts
                commits.append({
                    'hash': hash,
                    'author': author,
                    'email': email,
                    'date': date,
                    'message': message
                })
    return commits

def analyze_commits_by_author(commits):
    author_stats = defaultdict(int)
    for commit in commits:
        author_stats[commit['author']] += 1
    return dict(author_stats)

def analyze_commits_by_date(commits):
    date_stats = defaultdict(int)
    for commit in commits:
        date = commit['date'].split()[0]
        date_stats[date] += 1
    return dict(date_stats)

def analyze_commits_by_hour(commits):
    hour_stats = defaultdict(int)
    for commit in commits:
        time_part = commit['date'].split()[1]
        hour = time_part.split(':')[0]
        hour_stats[hour] += 1
    return dict(hour_stats)

def get_file_changes():
    command = 'git log --numstat --pretty=format:"%H"'
    output = run_git_command(command)
    
    file_stats = defaultdict(lambda: {'additions': 0, 'deletions': 0, 'commits': 0})
    
    lines = output.split('\n')
    for line in lines:
        if line and '\t' in line:
            parts = line.split('\t')
            if len(parts) == 3:
                additions, deletions, filename = parts
                if additions.isdigit() and deletions.isdigit():
                    file_stats[filename]['additions'] += int(additions)
                    file_stats[filename]['deletions'] += int(deletions)
                    file_stats[filename]['commits'] += 1
    
    return dict(file_stats)

def get_branch_info():
    branches = run_git_command("git branch -a").split('\n')
    return [b.strip().replace('* ', '') for b in branches if b.strip()]

def save_report_to_file(report_content, filename="git_report.txt"):
    with open(filename, 'w') as f:
        f.write(report_content)
    print(f"\nReport saved to: {filename}\n")

def generate_report():
    report = []
    
    report.append("=" * 70)
    report.append("GIT COMMIT HISTORY ANALYSIS REPORT")
    report.append("=" * 70)
    report.append(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("")
    
    commits = get_commit_history()
    
    report.append(f"Total Commits: {len(commits)}")
    report.append("")
    
    report.append("-" * 70)
    report.append("COMMITS BY AUTHOR")
    report.append("-" * 70)
    author_stats = analyze_commits_by_author(commits)
    for author, count in sorted(author_stats.items(), key=lambda x: x[1], reverse=True):
        percentage = (count / len(commits)) * 100
        report.append(f"{author}: {count} commits ({percentage:.1f}%)")
    report.append("")
    
    report.append("-" * 70)
    report.append("COMMITS BY DATE")
    report.append("-" * 70)
    date_stats = analyze_commits_by_date(commits)
    for date, count in sorted(date_stats.items(), reverse=True)[:10]:
        report.append(f"{date}: {count} commits")
    report.append("")
    
    report.append("-" * 70)
    report.append("COMMITS BY HOUR OF DAY")
    report.append("-" * 70)
    hour_stats = analyze_commits_by_hour(commits)
    for hour in sorted(hour_stats.keys()):
        report.append(f"{hour}:00 - {count} commits")
    report.append("")
    
    report.append("-" * 70)
    report.append("FILE CHANGE STATISTICS (Top 10)")
    report.append("-" * 70)
    file_stats = get_file_changes()
    sorted_files = sorted(file_stats.items(), key=lambda x: x[1]['additions'] + x[1]['deletions'], reverse=True)[:10]
    for filename, stats in sorted_files:
        total_changes = stats['additions'] + stats['deletions']
        report.append(f"{filename}:")
        report.append(f"  Additions: {stats['additions']}, Deletions: {stats['deletions']}, Total: {total_changes}")
        report.append(f"  Commits: {stats['commits']}")
        report.append("")
    
    report.append("-" * 70)
    report.append("BRANCHES")
    report.append("-" * 70)
    branches = get_branch_info()
    for branch in branches:
        report.append(f"  {branch}")
    report.append("")
    
    report.append("-" * 70)
    report.append("RECENT COMMITS (Last 10)")
    report.append("-" * 70)
    for commit in commits[:10]:
        report.append(f"Hash: {commit['hash'][:8]}")
        report.append(f"Author: {commit['author']} <{commit['email']}>")
        report.append(f"Date: {commit['date']}")
        report.append(f"Message: {commit['message']}")
        report.append("")
    
    report.append("=" * 70)
    report.append("END OF REPORT")
    report.append("=" * 70)
    
    report_content = '\n'.join(report)
    print(report_content)
    
    save_report_to_file(report_content)
    
    return report_content

os.chdir("automation_test")

generate_report()