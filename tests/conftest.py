import os
import shutil
import subprocess
import tomllib
from pathlib import Path

import pytest
import yaml
from copier import run_copy

ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = tomllib.loads((ROOT / "ctt.toml").read_text())


@pytest.fixture(scope="session")
def source(tmp_path_factory):
    path = tmp_path_factory.mktemp("source")
    shutil.copy(ROOT / "copier.yml", path)
    for name in ("template", "templates"):
        shutil.copytree(ROOT / name, path / name)
    return path


@pytest.fixture
def render(source, tmp_path):
    def copy(component=None, *, dest=None, **answers):
        root = component is None
        src = source if root else source / "templates" / component
        dest = dest or tmp_path / "project"
        if root:
            answers.setdefault("project_name", "Test Project")
        run_copy(
            str(src),
            dest,
            data=answers,
            defaults=True,
            quiet=True,
            unsafe=root,
            skip_tasks=True,
        )
        return dest

    return copy


@pytest.fixture(params=SCENARIOS["output"], ids=lambda name: Path(name).name)
def variant(request, source, tmp_path, run):
    # ctt clears its output directory before rendering each case.
    workspace = shutil.copytree(source, tmp_path / "matrix")
    shutil.copy(ROOT / "ctt.toml", workspace)
    run(workspace, "ctt", "--test-case", request.param)
    project = workspace / request.param

    data = SCENARIOS["defaults"] | SCENARIOS["output"][request.param]
    answers = {k: v for k, v in data.items() if not k.startswith("_")}
    saved = yaml.safe_load((project / ".copier-answers.yml").read_text())
    for key, value in answers.items():
        if isinstance(value, list):
            assert set(saved[key]) == set(value)
        else:
            assert saved[key] == value
    return project


@pytest.fixture
def run():
    def command(project, *args, check=True):
        env = os.environ.copy()
        env.pop("VIRTUAL_ENV", None)
        env["MISE_TRUSTED_CONFIG_PATHS"] = str(project)
        result = subprocess.run(
            args,
            cwd=project,
            check=False,
            env=env,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        if check and result.returncode:
            pytest.fail(f"{args} exited {result.returncode}\n{result.stdout}")
        return result

    return command
