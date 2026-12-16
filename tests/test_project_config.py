import json
from pathlib import Path


def test_default_project_config_has_valid_benchmark_settings():
    project = json.loads(Path("project.json").read_text(encoding="utf-8"))

    assert project["schema_version"] == 1
    assert project["render"]["width"] == 1920
    assert project["render"]["height"] == 1080
    assert project["render"]["fps"] == 24
    assert project["render"]["duration_seconds"] == 10
    assert project["engine"]["name"] == "blender"
    assert project["engine"]["device"] == "cpu"
