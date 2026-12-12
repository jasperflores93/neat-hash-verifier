from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_846504():
    raw = [" relay ", "pulse\n", "  ", "delta"]
    assert process_data(raw) == ["relay", "pulse", "delta"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
