# testejenkins

> ⚠️ **Código propositalmente VULNERÁVEL** — usado só para validar a esteira de análise
> (Jenkins + Gitleaks + Semgrep + Trivy + SonarQube). **Não execute nem reaproveite este código.**
> Todos os segredos aqui são falsos e aleatórios.

| Pasta | Linguagem | Problemas plantados | Quem deve detectar |
|---|---|---|---|
| `js/` | JavaScript (Node/Express) | `eval` com entrada do usuário, command injection, XSS refletido, segredo fixo no código, `lodash`/`express` antigos | Semgrep, Sonar, Trivy, Gitleaks |
| `html/` | HTML | DOM XSS (`innerHTML` com `location.hash`), script via HTTP, `target=_blank` sem `rel` | Semgrep, Sonar |
| `css/` | CSS | seletor duplicado, propriedade duplicada, bloco vazio, cor inválida | Sonar |
| `java/` | Java | SQL injection (`Statement` + concatenação), MD5, `Random` para token, senha fixa, `log4j-core 2.14.1` (Log4Shell) | Semgrep, Sonar, Trivy |
| `php/` | PHP | SQL injection, XSS, `include` dinâmico, `unserialize` de cookie, open redirect, MD5 de senha, senha fixa | Semgrep, Sonar |
| `python/` | Python (Flask) | `shell=True`, `pickle.loads`, `yaml.load`, SQL concatenado, `debug=True`, dependências antigas | Semgrep, Sonar, Trivy |
| `config/` | — | senha e API key em texto puro | Gitleaks, Trivy (secret) |
| `Dockerfile` | Docker | imagem `latest`, roda como root, `ADD` remoto, sem `HEALTHCHECK` | Trivy (misconfig), Semgrep |
