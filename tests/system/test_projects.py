import pytest
import yaml


def run_lint_workflow(project, run):
    workflow = yaml.safe_load((project / ".github/workflows/lint.yml").read_text())
    for step in workflow["jobs"]["lint"]["steps"]:
        if "run" in step:
            run(project, "bash", "-e", "-c", step["run"])


def run_bats(project, run):
    run(project, "git", "init", "-q", "-b", "main")
    run(project, "git", "add", "-A")
    run(project, "bats", "tests/bats")


def test_generated_project(variant, answers, run):
    if "mise" in answers["task_runner"]:
        run(variant, "mise", "lock", "--check")
    run(variant, "uv", "lock")
    if "github_actions" in answers["tooling"]:
        run_lint_workflow(variant, run)
    run(variant, "uv", "sync", "--all-extras", "--locked")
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


@pytest.mark.parametrize("runner", ["just", "mise"])
def test_local_hooks(render, run, runner):
    project = render(task_runner=[runner], structure=[], tooling=[])
    run(project, runner, "setup")
    run(project, "git", "config", "user.name", "test")
    run(project, "git", "config", "user.email", "test@example.invalid")
    run(project, "git", "add", ".pre-commit-config.yaml")
    probe = project / "probe.py"
    probe.write_text("def broken(:")
    run(project, "git", "add", probe)
    result = run(project, "git", "commit", "-m", "broken", check=False)
    assert result.returncode and "probe.py" in result.stdout
    probe.write_text("value = 1\n")
    run(project, "git", "add", probe)
    run(project, "git", "commit", "-m", "fixed")


def test_mise_hook_regenerates_missing_lock(render, run):
    project = render(task_runner=["mise"], structure=[], tooling=[])
    run(project, "mise", "setup")
    run(project, "git", "add", ".pre-commit-config.yaml", "mise.toml", "mise.lock")
    (project / "mise.lock").unlink()
    hook = ("uv", "run", "prek", "run", "mise-lock", "--files", "mise.toml")
    assert run(project, *hook, check=False).returncode
    run(project, "mise", "lock", "--check")
    run(project, *hook)
