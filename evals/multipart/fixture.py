"""Build a standalone history without importing the catalog or its Git settings."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
PROJECTS = HERE / "projects"


def git(repo, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", LC_ALL="C")
    for role in ("AUTHOR", "COMMITTER"):
        env[f"GIT_{role}_NAME"] = "Robin Lee"
        env[f"GIT_{role}_EMAIL"] = "robin@example.org"
        env[f"GIT_{role}_DATE"] = "2025-07-10T12:00:00Z"
    return subprocess.check_output(["git", *args], cwd=repo, env=env, text=True).strip()


def materialize(name, dest):
    project, _, case = name.partition("/")
    if project not in {p.name for p in PROJECTS.iterdir() if p.is_dir()}:
        raise ValueError(f"unknown project: {project}")
    source = PROJECTS / project
    if case and case not in {p.name for p in (source / "cases").iterdir() if p.is_dir()}:
        raise ValueError(f"unknown case: {case}")
    repo = dest.resolve()
    if repo.is_relative_to(HERE.parents[1]):
        raise ValueError("use a fresh destination outside the skills repository")
    shutil.copytree(source / "base", repo)
    git(repo, "init", "--template=", "--object-format=sha1", "-b", "main")
    git(repo, "add", "-f", ".")
    git(repo, "commit", "-qm", f"Import {project}")
    base = git(repo, "rev-parse", "HEAD")
    if case:
        patch = source / "cases" / case / "change.patch"
        git(repo, "am", "--committer-date-is-author-date", str(patch))
        if git(repo, "rev-parse", "HEAD^") != base:
            raise ValueError("expected one change")
    return base, git(repo, "rev-parse", "HEAD")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="project or project/case")
    parser.add_argument("dest", nargs="?", type=Path)
    args = parser.parse_args()
    dest = args.dest or Path(tempfile.mkdtemp()) / "repo"
    base, head = materialize(args.name, dest)
    print(f"{dest.resolve()}\nbase {base}\nhead {head}")
