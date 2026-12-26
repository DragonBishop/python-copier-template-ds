run "project_name" {
  command = plan

  variables {
    project = "example"
  }

  assert {
    condition     = output.project == "example"
    error_message = "The plan must expose the supplied project name."
  }
}
