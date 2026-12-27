import yaml
from copier import run_recopy


def load_manifests(project):
    manifests = {}
    for path in (project / "tekton").rglob("*.yaml"):
        resource = yaml.safe_load(path.read_text())
        assert resource["apiVersion"] == "tekton.dev/v1"
        assert resource["kind"] in {"Task", "Pipeline"}
        manifests[resource["kind"], resource["metadata"]["name"]] = resource["spec"]

    return manifests


def test_pipeline_references(render):
    project = render("ci-cd/tekton")
    assert {path.name for path in project.iterdir()} == {"tekton", ".copier-tekton.yml"}
    manifests = load_manifests(project)
    pipeline = manifests["Pipeline", "check-source"]
    [binding] = pipeline["tasks"]
    task = manifests["Task", binding["taskRef"]["name"]]
    [param] = binding["params"]
    assert param["name"] == task["params"][0]["name"]
    assert param["value"] == f"$(params.{pipeline['params'][0]['name']})"
    [workspace] = binding["workspaces"]
    assert workspace["name"] == task["workspaces"][0]["name"]
    assert workspace["workspace"] == pipeline["workspaces"][0]["name"]


def test_recopy_preserves_manifest_edits(render):
    project = render("ci-cd/tekton")
    paths = list((project / "tekton").rglob("*.yaml"))
    for path in paths:
        path.write_text("# Local changes\n" + path.read_text())
    run_recopy(project, answers_file=".copier-tekton.yml", defaults=True, quiet=True)
    for path in paths:
        assert path.read_text().startswith("# Local changes\n")
