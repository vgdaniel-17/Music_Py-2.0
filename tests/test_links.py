from musicpy.links import read_links


def test_normal_file(tmp_path):
    f = tmp_path / "links.txt"
    f.write_text("https://a\nhttps://b\nhttps://c\n", encoding="utf-8")
    assert read_links(f) == ["https://a", "https://b", "https://c"]


def test_duplicates_keep_order(tmp_path):
    f = tmp_path / "links.txt"
    f.write_text("https://b\nhttps://a\nhttps://b\nhttps://c\nhttps://a\n", encoding="utf-8")
    assert read_links(f) == ["https://b", "https://a", "https://c"]


def test_blank_lines(tmp_path):
    f = tmp_path / "links.txt"
    f.write_text("\nhttps://a\n\n   \nhttps://b\n\n", encoding="utf-8")
    assert read_links(f) == ["https://a", "https://b"]


def test_strips_whitespace(tmp_path):
    f = tmp_path / "links.txt"
    f.write_text("  https://a  \n\thttps://b\n", encoding="utf-8")
    assert read_links(f) == ["https://a", "https://b"]


def test_missing_file(tmp_path):
    assert read_links(tmp_path / "nope.txt") == []


def test_empty_file(tmp_path):
    f = tmp_path / "links.txt"
    f.write_text("", encoding="utf-8")
    assert read_links(f) == []


def test_does_not_rewrite_file(tmp_path):
    f = tmp_path / "links.txt"
    original = "https://a\nhttps://a\n\nhttps://b\n"
    f.write_text(original, encoding="utf-8")
    read_links(f)
    assert f.read_text(encoding="utf-8") == original
