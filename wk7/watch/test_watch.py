from watch import parse


def test_embedded_video():
    html = '<iframe src="https://www.youtube.com/embed/abc_12-3"></iframe>'
    assert parse(html) == "https://youtu.be/abc_12-3"


def test_unrelated_source():
    assert parse('<iframe src="https://example.org/embed/abc"></iframe>') is None


def test_no_iframe():
    assert parse("https://www.youtube.com/embed/abc") is None
