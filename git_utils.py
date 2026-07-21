from pathlib import Path
import tempfile
from git import Repo


IMPORTANT_NON_JAVA = {
    "pom.xml",
    "README.md",
    "application.yml",
    "application.yaml",
    "application.properties",
    "schema.sql",
    "data.sql"
}


def clone_repo(repo_url):
    temp_dir = tempfile.mkdtemp()

    Repo.clone_from(
        repo_url,
        temp_dir
    )

    return Path(temp_dir)


def get_project_files(repo_path):
    files = []

    files.extend(
        repo_path.rglob("*.java")
    )

    for path in repo_path.rglob("*"):
        if (
            path.is_file()
            and path.name in IMPORTANT_NON_JAVA
        ):
            files.append(path)

    return files