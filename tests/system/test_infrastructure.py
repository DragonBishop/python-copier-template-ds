import pytest
import yaml

ANSIBLE = ("uvx", "--from", "ansible-core==2.22.0")
COLLECTION = "ansible/ansible_collections/local/project"


@pytest.fixture
def project(render):
    return render("ci-cd/github-actions")


@pytest.fixture
def ansible_project(project, render, monkeypatch):
    monkeypatch.delenv("ANSIBLE_CONFIG", raising=False)
    monkeypatch.delenv("ANSIBLE_COLLECTIONS_PATH", raising=False)
    return render("infrastructure/ansible", dest=project)


def workflow(project):
    return yaml.safe_load(
        (project / ".github/workflows/infrastructure.yml").read_text()
    )


def check_script(project, pattern, action):
    assert list(project.glob(pattern))
    steps = workflow(project)["jobs"]["check"]["steps"]
    condition = f"hashFiles('{pattern}') != ''"
    setup, check = [step for step in steps if step.get("if") == condition]
    assert setup["uses"].startswith(f"{action}@")
    return check["run"]


def test_workflow_checks_out_with_read_only_access(project):
    config = workflow(project)
    assert config["permissions"] == {"contents": "read"}
    checkout = config["jobs"]["check"]["steps"][0]
    assert checkout["uses"].startswith("actions/checkout@")


def test_opentofu_checks_leave_no_state(project, render, run):
    render("infrastructure/opentofu", dest=project)
    assert not (project / "pyproject.toml").exists()
    script = check_script(project, "infra/*/plan/*.tf", "opentofu/setup-opentofu")
    run(project, "bash", "-e", "-c", script)
    assert not list(project.rglob("*.tfstate"))


def test_ansible_checks_run_molecule(ansible_project, run):
    pattern = "ansible/ansible_collections/*/*/playbooks/site.yml"
    script = check_script(ansible_project, pattern, "astral-sh/setup-uv")
    result = run(ansible_project, "bash", "-e", "-c", script)
    assert "local.project.example" in result.stdout
    assert "idempotence" in result.stdout


def test_playbook_runs_from_repository_root(ansible_project, run):
    assert not (ansible_project / "pyproject.toml").exists()
    assert (ansible_project / "ansible.cfg").is_file()
    assert not (ansible_project / "ansible/ansible.cfg").exists()
    run(ansible_project, *ANSIBLE, "ansible-playbook", "local.project.site")


def test_collection_builds(ansible_project, run):
    run(ansible_project, *ANSIBLE, "ansible-galaxy", "collection", "build", COLLECTION)
