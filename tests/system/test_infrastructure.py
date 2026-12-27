import pytest
import yaml


@pytest.mark.parametrize("component", ["ansible", "opentofu"])
def test_actions_checks(render, run, component, monkeypatch):
    project = render("ci-cd/github-actions")
    workflow = yaml.safe_load(
        (project / ".github/workflows/infrastructure.yml").read_text()
    )
    assert workflow["permissions"] == {"contents": "read"}
    steps = workflow["jobs"]["check"]["steps"]
    assert steps[0]["uses"].startswith("actions/checkout@")
    render(f"infrastructure/{component}", dest=project)
    assert not (project / "pyproject.toml").exists()
    if component == "ansible":
        monkeypatch.delenv("ANSIBLE_CONFIG", raising=False)
        monkeypatch.delenv("ANSIBLE_COLLECTIONS_PATH", raising=False)
        assert (project / "ansible.cfg").is_file()
        assert not (project / "ansible/ansible.cfg").exists()
        pattern = "ansible/ansible_collections/*/*/playbooks/site.yml"
        tool = "astral-sh/setup-uv"
    else:
        pattern = "infra/*/plan/*.tf"
        tool = "jdx/mise-action"
    assert list(project.glob(pattern))
    setup, check = [s for s in steps if s.get("if") == f"hashFiles('{pattern}') != ''"]
    assert setup["uses"].startswith(f"{tool}@")
    result = run(project, "bash", "-e", "-c", check["run"])
    assert not list(project.rglob("*.tfstate"))
    if component == "ansible":
        assert "local.project.example" in result.stdout
        assert "idempotence" in result.stdout
        run(
            project,
            "uvx",
            "--from",
            "ansible-core==2.22.0",
            "ansible-playbook",
            "local.project.site",
        )
        run(
            project,
            "uvx",
            "--from",
            "ansible-core==2.22.0",
            "ansible-galaxy",
            "collection",
            "build",
            "ansible/ansible_collections/local/project",
        )
