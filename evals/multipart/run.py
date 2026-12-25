"""Run a single case against one or two snapshots of skills/."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from fixture import HERE, PROJECTS, git, materialize

COMMON = "multipart-review-common"


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def reviewer_config(model, bundle):
    skills = bundle / "skills"
    skill = skills / COMMON / "SKILL.md"
    body = skill.read_text(encoding="utf-8-sig")
    if body.startswith("---\n"):
        lines = body[4:].split("\n")
        for index, line in enumerate(lines):
            if line.rstrip() == "---":
                body = "\n".join(lines[index + 1:])
                break
        else:
            raise ValueError(f"unclosed skill front matter in {skill}")
    if not body.strip():
        raise ValueError(f"empty skill body in {skill}")
    # required_skills checks availability, not prompt contents. Pass the skill
    # as a literal to Tau's Handlebars renderer so Markdown is not evaluated.
    literal = json.dumps(
        f"Active eval skill snapshot: `{skills}`.\n"
        "Resolve a bundled skill's relative file references from its directory "
        "under this snapshot (for example, "
        f"`{skills}/multipart-review-prose/references/phrases.md`). "
        "Do not look for those files in other checkouts or skill installations.\n\n"
        f"# {COMMON}\n\n{body}",
        ensure_ascii=False,
    )
    reviewer = {
        "description": "Review changes using multipart review.",
        "required_skills": [COMMON],
        "prompt_fragments": [{
            "name": COMMON, "section": "skill", "priority": 100,
            "text": "{{#with " + literal + "}}{{{this}}}{{/with}}",
        }],
    }
    return {
        "agents": {
            "model": model,
            "role_groups": {"support": {"roles": {"reviewer": reviewer}}},
        },
    }


def trial(directory, bundle, args, tau, template, prompt):
    with tempfile.TemporaryDirectory() as work:
        repo = Path(work) / "repo"
        shutil.copytree(template, repo)
        base = git(repo, "rev-parse", "HEAD^")
        head = git(repo, "rev-parse", "HEAD")
        (directory / "prompt.txt").write_text(prompt)
        config = directory / "harness.yaml"
        save(config, reviewer_config(args.model, bundle))
        command = [
            tau, "--harness-config-file", config, "--harness-state-dir", directory / "state",
            "--role", "reviewer", "--agents-dir", bundle,
            "exec", "--nested=isolated", "--json", "--timeout", args.timeout,
            "--accounting-file", directory / "accounting.jsonl", "-",
        ]
        # Avoid ambient project paths in shell environment and discovery.
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env["PWD"] = str(repo)
        for key in ("OLDPWD", "TAU_AGENTS_DIRS", "TAU_MODEL_ALIASES",
                    "TAU_PROVIDER_ALIASES", "TAU_ENABLE_EXTENSIONS", "TAU_PROFILE"):
            env.pop(key, None)
        with (directory / "stderr.log").open("w") as log:
            result = subprocess.run(command, cwd=repo, env=env, input=prompt,
                                    text=True, stdout=subprocess.PIPE, stderr=log)
        (directory / "result.json").write_text(result.stdout)
        save(directory / "run.json", {
            "case": args.case, "base": base, "head": head, "bundle": bundle.name,
            "command": list(map(str, command)), "exit": result.returncode,
            "status": git(repo, "status", "--porcelain", "--ignored"),
            "final_head": git(repo, "rev-parse", "HEAD"),
        })
        if not result.stdout:
            return False
        data = json.loads(result.stdout)
        if not isinstance(data, dict) or not data.get("agent_id"):
            return False
        with (directory / "tools.jsonl").open("w") as trace, \
                (directory / "trace.log").open("w") as log:
            export = subprocess.run([
                tau, "agent", "trace", data["agent_id"],
                "--agents-dir", directory / "state/agents", "--include-descendants",
                "--format", "agent-tools-jsonl", "--mode", "full",
            ], cwd=repo, env=env, stdout=trace, stderr=log)
        return (not result.returncode and data.get("ok") is True and not export.returncode
                and (directory / "accounting.jsonl").is_file())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", help="project/case")
    parser.add_argument("--model", required=True, help="forwarded profile/model")
    parser.add_argument("--a", type=Path, default=HERE.parents[1] / "skills")
    parser.add_argument("--b", type=Path)
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--timeout", default="10m")
    args = parser.parse_args()
    if args.case.count("/") != 1 or not args.case.split("/")[1] or args.repeat < 1:
        parser.error("expected project/case and positive repeat count")
    if not os.getenv("TAU_FORWARDED_CONFIG_DIR"):
        parser.error("run inside a forwarding-enabled Tau shell")
    tau = shutil.which("tau")
    if not tau:
        parser.error("tau not on PATH")
    tau = Path(tau).absolute()
    root = Path(tempfile.mkdtemp(prefix="reviews-"))
    print(root, flush=True)
    (root / "version.txt").write_bytes(subprocess.check_output([tau, "--version"]))
    variants = ["a"]
    if args.b:
        variants.append("b")
    for label in variants:
        source = getattr(args, label)
        if not (source / COMMON / "SKILL.md").is_file():
            parser.error(f"missing {COMMON} in {source}")
        shutil.copytree(source, root / label / "skills")
    success = True
    with tempfile.TemporaryDirectory() as work:
        template = Path(work) / "repo"
        _, head = materialize(args.case, template)
        project, case = args.case.split("/")
        source = PROJECTS / project / "cases" / case
        shutil.copyfile(source / "expect.yaml", root / "expect.yaml")
        request = (source / "request.txt").read_text()
        prompt = (
            f"Please perform a multipart review of Git commit {head}. "
            f"Return the consolidated review.\n\nOriginal change request:\n{request}"
        )
        for n in range(args.repeat):
            for label in variants:
                directory = root / f"{n + 1:03}-{label}"
                directory.mkdir()
                try:
                    ok = trial(directory, root / label, args, tau, template, prompt)
                except (OSError, ValueError, subprocess.CalledProcessError) as error:
                    (directory / "error.txt").write_text(str(error))
                    ok = False
                print(directory.name, "complete" if ok else "error", flush=True)
                success &= ok
            variants.reverse()
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
