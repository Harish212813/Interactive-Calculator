from calculator.cli import main


def test_main_add(monkeypatch, capsys):
    inputs = iter(["add", "2", "3", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "Welcome to the Interactive Calculator!" in captured.out
    assert "Result: 5.0" in captured.out
    assert "Goodbye!" in captured.out


def test_main_invalid_operation(monkeypatch, capsys):
    inputs = iter(["power", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "Invalid operation. Please try again." in captured.out


def test_main_invalid_number(monkeypatch, capsys):
    inputs = iter(["add", "abc", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "Error:" in captured.out


def test_main_divide_by_zero(monkeypatch, capsys):
    inputs = iter(["divide", "10", "0", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "Error: Cannot divide by zero" in captured.out


def test_main_subtract(monkeypatch, capsys):
    inputs = iter(["subtract", "10", "4", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "Result: 6.0" in captured.out


def test_main_multiply(monkeypatch, capsys):
    inputs = iter(["multiply", "3", "5", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "Result: 15.0" in captured.out


def test_main_divide(monkeypatch, capsys):
    inputs = iter(["divide", "10", "2", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()
    assert "Result: 5.0" in captured.out