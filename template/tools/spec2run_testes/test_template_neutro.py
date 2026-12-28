"""B1 da 3.0-b: o template não carrega nada do piloto e o config só falha por valor a preencher."""
import json, os, re
import pytest
from spec2run import core

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PROIBIDOS = re.compile(r"minhapesquisa|carlosyano|netliving|alibaba|token plan", re.I)


def _arquivos():
    for base, dirs, files in os.walk(RAIZ):
        dirs[:] = [d for d in dirs if d not in ("__pycache__", ".pytest_cache", ".git")]
        for f in files:
            # este arquivo e ORIGEM.md citam o nome de propósito; test_kit já tem a própria lista de proibidos
            if f in ("test_template_neutro.py", "ORIGEM.md", "test_kit.py"):
                continue
            yield os.path.join(base, f)


def test_nenhum_arquivo_cita_o_piloto():
    achados = []
    for a in _arquivos():
        try:
            t = open(a, encoding="utf-8").read()
        except UnicodeDecodeError:
            continue
        if PROIBIDOS.search(t):
            achados.append(os.path.relpath(a, RAIZ))
    assert not achados, achados


def test_config_so_falha_por_valor_a_preencher():
    cfg = json.load(open(os.path.join(RAIZ, ".spec2run", "config.json"), encoding="utf-8"))
    with pytest.raises(core.ErroFL) as e:
        core.validar_config(cfg)
    erros = str(e.value).split("\n- ")[1:]
    assert erros and all(x.startswith("preencha ") for x in erros), erros


def test_config_neutro_nao_traz_decisao_do_piloto():
    cfg = json.load(open(os.path.join(RAIZ, ".spec2run", "config.json"), encoding="utf-8"))
    assert "plano_pessoal_risco_assumido" not in cfg
    assert cfg["nivel_minimo"] == "PADRAO"
    assert all(h.startswith("<VALIDAR") for h in cfg["humanos"])
