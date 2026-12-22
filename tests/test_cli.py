from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_49ebea():
    raw = [" bravo ", "cobalt\n", "  ", "charlie"]
    assert process_data(raw) == ["bravo", "cobalt", "charlie"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
