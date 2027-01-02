"""D484: what stops a command from outside is said in words, never as a traceback."""

from __future__ import annotations

import http.client
import io
import os
import subprocess
import sys

import pytest

from napkinstack import attest, cli, doctor
from napkinstack.fitness import manifests

ENGINE = [sys.executable, "-c", "import sys; from napkinstack.cli import main; sys.exit(main())"]


@pytest.mark.parametrize("name, content", [
    (".copier-answers.yml", b"<<<<<<< a\nforge: none\n=======\n"), ("modules/web/MANIFEST.yaml", b"module: {name: caf\xe9}\n")])
def test_a_file_of_the_project_s_that_cannot_be_read_is_named(tmp_path, capsys, name, content):
    (tmp_path / ".copier-answers.yml").write_text("forge: none\n", encoding="utf-8")
    (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
    (tmp_path / name).write_bytes(content)
    command = "doctor" if name.startswith(".") else "manifests"
    assert cli.main([command, "--root", str(tmp_path)]) == 1
    assert f"FAIL [{command}] {name} cannot be read" in capsys.readouterr().out


def test_a_file_name_that_is_not_utf_8_stops_nothing(tmp_path):
    (tmp_path / "modules/web").mkdir(parents=True)
    (tmp_path / "modules/web/MANIFEST.yaml").write_text("commands: {check: 'true'}\n", encoding="utf-8")
    try:
        (tmp_path / "modules/web" / os.fsdecode(b"caf\xe9.py")).write_text("x = 1\n", encoding="utf-8")
    except OSError:
        pytest.skip("this file system holds UTF-8 names alone")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    for command, code in (["check", "web"], 0), (["manifests"], 1):  # M7 shows the name, escaped
        done = subprocess.run([*ENGINE, *command, "--root", str(tmp_path)], capture_output=True, text=True)
        assert (done.returncode, done.stderr) == (code, ""), done.stderr


@pytest.mark.parametrize("command", [["doctor"], ["init", "new", "--project-name", "D", "--forge", "none", "--owner-team", "a"]])
def test_without_git_the_command_says_so_and_writes_nothing(tmp_path, command):
    (tmp_path / "project").mkdir()
    (tmp_path / "project/.copier-answers.yml").write_text("forge: none\n", encoding="utf-8")
    done = subprocess.run([*ENGINE, *command], cwd=tmp_path / "project", capture_output=True, text=True,
                          env={**os.environ, "PATH": str(tmp_path)})
    assert done.returncode == 1 and "git is not installed, or not on the PATH" in done.stdout, done.stdout + done.stderr
    assert "Traceback" not in done.stderr and not (tmp_path / "project/new").exists()


def test_a_git_refusal_nobody_answered_is_said_with_git_s_words(tmp_path, monkeypatch, capsys):
    def refuse(argv):
        raise subprocess.CalledProcessError(128, ["git", "commit-tree", "x"], stderr="Please tell me who you are.\n")

    monkeypatch.setattr(cli, "_dispatch", refuse)
    assert cli.main(["claim", "D1", "--root", str(tmp_path)]) == 1
    assert "FAIL [claim] git commit-tree refused:\n      Please tell me who you are." in capsys.readouterr().out


def test_an_interruption_and_a_reader_gone_print_no_traceback(monkeypatch, capsys):
    def stop(argv):
        raise KeyboardInterrupt

    monkeypatch.setattr(cli, "_dispatch", stop)
    assert cli.main(["plan"]) == 130 and "STOPPED" in capsys.readouterr().err
    reader, writer = os.pipe()
    os.close(reader)
    done = subprocess.run([*ENGINE, "--help"], stdout=writer, stderr=subprocess.PIPE, text=True)
    os.close(writer)
    assert (done.returncode, done.stderr) == (141, "")


def test_a_closed_output_changes_no_verdict(tmp_path):
    (tmp_path / "modules/web").mkdir(parents=True)
    (tmp_path / "modules/web/MANIFEST.yaml").write_text("commands: {check: 'true'}\n", encoding="utf-8")
    done = subprocess.run(["sh", "-c", '"$@" >&-', "sh", *ENGINE, "check", "web", "--root", str(tmp_path)],
                          stderr=subprocess.PIPE, text=True)
    assert (done.returncode, done.stderr) == (0, "")


def test_attest_reads_a_tracked_file_name_that_is_not_utf_8(tmp_path):
    try:
        (tmp_path / os.fsdecode(b"caf\xe9.py")).write_text("x = 1\n", encoding="utf-8")
    except OSError:
        pytest.skip("this file system holds UTF-8 names alone")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "-A"], cwd=tmp_path, check=True)
    assert attest._masked(tmp_path) == []


def test_a_module_doubled_by_a_link_is_refused(tmp_path):
    """D484: `boundaries` kept the link's path, and passed an import written with the other."""
    for name in ("modules/web", "apps"):
        (tmp_path / name).mkdir(parents=True)
    (tmp_path / "modules/web/MANIFEST.yaml").write_text("module: {name: web}\n", encoding="utf-8")
    (tmp_path / "apps/web").symlink_to("../modules/web")
    assert list(manifests.doubled(manifests.find_manifests(tmp_path))) == ["web"]


def test_attest_names_who_signs_when_the_name_is_not_utf_8(tmp_path, monkeypatch):
    monkeypatch.setenv("GIT_COMMITTER_NAME", os.fsdecode(b"Ren\xe9"))
    monkeypatch.setenv("GIT_COMMITTER_EMAIL", "r@example.org")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    who, address = attest._identity(tmp_path)
    assert who.encode("utf-8") == b"Ren? <r@example.org>" and address == "r@example.org"


def test_a_fault_of_the_engine_s_keeps_its_traceback(tmp_path, monkeypatch):
    def fault(argv):
        raise FileNotFoundError(2, "No such file", "something.txt")

    monkeypatch.setattr(cli, "_dispatch", fault)
    with pytest.raises(FileNotFoundError):
        cli.main(["plan", "--root", str(tmp_path)])


def test_an_answer_cut_short_leaves_the_setting_not_verified(monkeypatch):
    class Cut(io.BytesIO):
        status = 200

        def read(self, *_):
            raise http.client.IncompleteRead(b"{")

    monkeypatch.setattr(doctor.urllib.request, "urlopen", lambda request, timeout: Cut())
    with pytest.raises(doctor.NotVerified):
        doctor.GitHub("o/r", "t", "https://api.github.com").get("")
