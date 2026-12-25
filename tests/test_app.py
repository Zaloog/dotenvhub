import pytest

from dotenvhub import app


@pytest.mark.parametrize(
    "name_args, expected_name",
    [([], ".env"), (["--name", "local.env"], "local.env")],
)
def test_copy(monkeypatch, tmp_path, test_data_path, name_args, expected_name):
    (test_data_path / "env_file").write_text("USER=TESTUSER\n")
    cwd = tmp_path / "cwd"
    cwd.mkdir()
    monkeypatch.chdir(cwd)
    monkeypatch.setattr(app, "ENV_FILE_DIR_PATH", test_data_path)

    app.main(["copy", "env_file", *name_args])

    assert (cwd / expected_name).read_text() == "USER=TESTUSER\n"
