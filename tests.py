from main import save_to_file

def test_save_to_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    save_to_file("Mojito")
    content = (tmp_path / "cocktails.txt").read_text()
    assert content == "Mojito\n"