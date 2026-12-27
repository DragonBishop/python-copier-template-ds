from uuid import uuid4


def test_application_image(render, run):
    project = render(project_name="Image Test", structure=[], tooling=[])
    render("ci-cd/containers", dest=project)
    run(project, "uv", "lock")
    image = f"copier-test:{uuid4().hex}"
    run(project, "docker", "build", "-t", image, "-f", "Containerfile", ".")
    try:
        run(
            project,
            "docker",
            "run",
            "--rm",
            "--network=none",
            image,
            "python",
            "-c",
            "import os, image_test; assert os.getuid() != 0 and image_test.__version__",
        )
    finally:
        run(project, "docker", "image", "rm", image)
