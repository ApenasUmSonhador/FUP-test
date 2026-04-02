import runpy

ARQUIVO = "exemplo_de_solucao.py"


def test_troco_186(monkeypatch, capsys):
    # simula entrada do usuário
    monkeypatch.setattr("builtins.input", lambda: "186")

    # executa o arquivo
    runpy.run_path(ARQUIVO)

    # captura saída
    captured = capsys.readouterr().out.strip()

    esperado = "\n".join(
        [
            "1 nota(s) de R$100",
            "1 nota(s) de R$50",
            "1 nota(s) de R$20",
            "1 nota(s) de R$10",
            "1 nota(s) de R$5",
            "0 nota(s) de R$2",
            "1 moeda(s) de R$1",
        ]
    )

    assert captured == esperado


def test_troco_200(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda: "200")

    runpy.run_path(ARQUIVO)

    captured = capsys.readouterr().out.strip()

    esperado = "\n".join(
        [
            "2 nota(s) de R$100",
            "0 nota(s) de R$50",
            "0 nota(s) de R$20",
            "0 nota(s) de R$10",
            "0 nota(s) de R$5",
            "0 nota(s) de R$2",
            "0 moeda(s) de R$1",
        ]
    )

    assert captured == esperado


def test_troco_0(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda: "0")
    runpy.run_path(ARQUIVO)

    captured = capsys.readouterr().out.strip()

    esperado = "\n".join(
        [
            "0 nota(s) de R$100",
            "0 nota(s) de R$50",
            "0 nota(s) de R$20",
            "0 nota(s) de R$10",
            "0 nota(s) de R$5",
            "0 nota(s) de R$2",
            "0 moeda(s) de R$1",
        ]
    )

    assert captured == esperado


def test_troco_1(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda: "1")
    runpy.run_path(ARQUIVO)

    captured = capsys.readouterr().out.strip()

    esperado = "\n".join(
        [
            "0 nota(s) de R$100",
            "0 nota(s) de R$50",
            "0 nota(s) de R$20",
            "0 nota(s) de R$10",
            "0 nota(s) de R$5",
            "0 nota(s) de R$2",
            "1 moeda(s) de R$1",
        ]
    )

    assert captured == esperado


def test_troco_7(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda: "7")
    runpy.run_path(ARQUIVO)

    captured = capsys.readouterr().out.strip()

    esperado = "\n".join(
        [
            "0 nota(s) de R$100",
            "0 nota(s) de R$50",
            "0 nota(s) de R$20",
            "0 nota(s) de R$10",
            "1 nota(s) de R$5",
            "1 nota(s) de R$2",
            "0 moeda(s) de R$1",
        ]
    )

    assert captured == esperado


def test_troco_73(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda: "73")
    runpy.run_path(ARQUIVO)

    captured = capsys.readouterr().out.strip()

    esperado = "\n".join(
        [
            "0 nota(s) de R$100",
            "1 nota(s) de R$50",
            "1 nota(s) de R$20",
            "0 nota(s) de R$10",
            "0 nota(s) de R$5",
            "1 nota(s) de R$2",
            "1 moeda(s) de R$1",
        ]
    )

    assert captured == esperado
