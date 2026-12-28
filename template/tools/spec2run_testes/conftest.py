"""Testes da ferramenta Spec2Run (3.0-a). Rodam com: python3 -m pytest tools/spec2run_testes
Não dependem de rede, de IA nem do restante do repositório: cada teste monta o que precisa."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def config_preenchido():
    """O config.json do template tem valores <VALIDAR ...> de propósito. Para testar a ferramenta, preenche com valores quaisquer."""
    import json
    cfg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".spec2run", "config.json"), encoding="utf-8"))

    def preencher(o):
        if isinstance(o, dict):
            return {k: preencher(v) for k, v in o.items()}
        if isinstance(o, list):
            return [preencher(v) for v in o]
        if isinstance(o, str) and o.startswith("<VALIDAR"):
            return "cmd {arquivos}" if "{arquivos}" in o else "x"
        return o
    return preencher(cfg)
