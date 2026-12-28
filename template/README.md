# Template neutro do Spec2Run (rascunho)

Base de arquivos do robô e do conferidor do Spec2Run para um sistema novo, sem nada do piloto. Para usar, `config.json` precisa dos valores `<VALIDAR ...>` preenchidos: enquanto houver um, a ferramenta recusa rodar (de propósito).

- `tools/spec2run`: ferramenta (só biblioteca padrão do Python).
- `tools/spec2run_testes`: testes da ferramenta (`python3 -m pytest tools/spec2run_testes`).
- `.spec2run`: configuração, papéis, modelos e kit do chat.
- `.github/workflows/spec2run.yml`: o robô. É o arquivo protegido: quem instala copia à mão.

Este repositório é público e serve o site spec2run.com.br pelo GitHub Pages. Os arquivos desta pasta ficam, por isso, acessíveis em `spec2run.com.br/template/...`. Nunca coloque aqui chave, dado real ou conteúdo de sistema algum.
