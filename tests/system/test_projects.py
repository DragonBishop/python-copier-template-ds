def run_bats(project, run):
    run(project, "git", "init", "-q", "-b", "main")
    run(project, "git", "add", "-A")
    run(project, "bats", "tests/bats")


def test_generated_project(variant, answers, run):
    if "mise" in answers["task_runner"]:
        run(variant, "mise", "lock", "--check")
    run(variant, "uv", "sync", "--group", "lint")
    run(variant, "uv", "lock", "--check")
    run(variant, "uv", "run", "ruff", "format", "--check", "--diff", ".")
    run(variant, "uv", "run", "ruff", "check", ".")
    run(variant, "uv", "sync", "--all-extras", "--all-groups")
    run(variant, "uv", "run", "pytest")

    if "bats" in answers["tooling"]:
        run_bats(variant, run)


def test_cli_setup(source, tmp_path, run):
    project = tmp_path / "cli"
    options = ("--trust", "--defaults", "--quiet")
    data = ("-d", "project_name=CLI Demo", "-d", "structure=[]", "-d", "tooling=[]")
    run(tmp_path, "copier", "copy", *options, *data, source, project)
    assert (project / "uv.lock").is_file()
    if not (project / ".git/hooks/pre-commit").is_file():
        assert "prek" in run(project, "git", "hook", "list", "pre-commit").stdout
    run(project, "uv", "run", "--locked", "pytest")
