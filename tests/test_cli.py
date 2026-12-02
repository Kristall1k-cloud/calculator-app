import sys
import io
from src.cli import run_cli
from calculator_codes import calculate

def test_cli_calculation(monkeypatch, capsys):
    # Эмулируем запуск: python launcher.py --cli 2+2
    monkeypatch.setattr(sys, "argv", ["launcher.py", "--cli", "2+2"])
    run_cli()
    captured = capsys.readouterr()
    assert "2+2 = 4" in captured.out

def test_cli_invalid_expression(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["launcher.py", "--cli", "2+"])
    run_cli()
    captured = capsys.readouterr()
    assert "Ошибка" in captured.out