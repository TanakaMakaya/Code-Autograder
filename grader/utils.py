import tempfile
import git
import os

def check_files_in_repo(repo_url):
    required_files = ["index.html", "script.js"]
    result = {"repo": repo_url, "checks": {}}

    with tempfile.TemporaryDirectory() as tmpdir:
        git.Repo.clone_from(repo_url, tmpdir)
        files_in_repo = os.listdir(tmpdir)

        for file in required_files:
            result["checks"][file] = file in files_in_repo

    # Calculate score (just for fun)
    passed = sum(result["checks"].values())
    result["score"] = f"{(passed / len(required_files)) * 100}%"
    return result
