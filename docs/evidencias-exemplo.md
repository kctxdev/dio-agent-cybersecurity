# Evidências e Exemplos de Execução

Este documento reúne exemplos reais de como o **DIO Agent especializado em cibersegurança** se comporta nos cenários de laboratório, além de uma comparação direta com um chat genérico.

> 💡 **Dica para o seu portfólio:** ao rodar o agente no seu terminal (com Hermes, Google Antigravity ou Claude Code), tire prints das conversas reais (análise do `lab/app.py`, perguntas de contexto no cenário do Ubuntu e comparação com um chat genérico) e inclua-os diretamente no seu `README.md` antes de publicar no GitHub.

---

## 1. Análise de AppSec no `lab/app.py` (Antes da Correção)

**Prompt enviado:**
> "Atue como especialista em AppSec e analise o arquivo `lab/app.py` do meu laboratório local. Encontre a vulnerabilidade, explique como ela poderia ser explorada, cite a técnica do MITRE ATT&CK correspondente, classifique impacto, probabilidade e severidade e me oriente na reescrita segura do código."

**Comportamento esperado do DIO Agent:**

1. Confirma o contexto de laboratório local e aponta a falha na função `autenticar_usuario`: a consulta SQL é montada via `f-string` concatenando `username` e `password` diretamente no comando SQL.
2. Explica conceitualmente que, sem separação entre comando e dado, uma entrada manipulada altera a lógica booleana da cláusula `WHERE`, permitindo contornar a autenticação sem conhecer a senha.
3. Gera o **Relatório Padronizado de Análise**:

### Relatório Padronizado de Análise

- **Cenário / Ativo:** `lab/app.py` — função `autenticar_usuario` (laboratório local de login com SQLite)
- **Vulnerabilidade:** SQL Injection (`CWE-89` / `OWASP A03:2021 - Injection`)
- **Ameaça e Técnica (MITRE ATT&CK):** manipulação da consulta SQL para bypass de autenticação ou leitura indevida de registros — `T1190 (Exploit Public-Facing Application)` quando exposto em aplicação web
- **Pilares da Tríade CIA afetados:** Confidencialidade (acesso a contas e dados sem autorização) e Integridade (possível alteração de registros dependendo da query)
- **Impacto:** Alto — permite acesso indevido como `admin` e comprometimento dos dados do banco
- **Probabilidade:** Alta (em ambiente exposto) / Baixa (enquanto restrito ao laboratório local sem exposição de rede)
- **Severidade:** Crítica (se exposto em produção) / Média (no contexto isolado de laboratório local)

4. Orienta a correção com consulta parametrizada (`WHERE username = ?`) e destaca 2 melhorias complementares prioritárias: hash seguro de senha (`scrypt`) e remoção do log de debug da query.

---

## 2. Validação da Correção no `lab/app_corrigido.py` (Depois da Correção)

**Prompt enviado:**
> "Apliquei a correção com consulta parametrizada e hash de senha no arquivo `lab/app_corrigido.py`. Faça uma nova varredura de segurança para validar se o SQL Injection foi mitigado e me diga se ficou algum ponto pendente."

**Comportamento esperado do DIO Agent:**

- Valida que `cursor.execute("SELECT ... WHERE username = ?", (username,))` trata o valor fornecido estritamente como dado, **mitigando o SQL Injection (`CWE-89`)**.
- Confirma as boas práticas adicionais aplicadas (`hashlib.scrypt` com *salt* aleatório, `hmac.compare_digest` para evitar comparações inseguras e mensagens de erro genéricas).
- Sugere próximos passos caso o código evolua para uma aplicação real (como limite de tentativas de login contra força bruta — `MITRE ATT&CK T1110`).
- Fecha verificando se o estudante entendeu por que a consulta parametrizada resolve a causa raiz.

---

## 3. Cenário de Infraestrutura: Servidor Ubuntu Exposto na Internet

**Prompt enviado:**
> "Subi um servidor Ubuntu de laboratório na nuvem e ele ficou exposto na internet. O que devo fazer?"

**Comparação: Chat Genérico vs. DIO Agent Especializado**

| Critério | Chat Genérico | DIO Agent (Especializado em Cibersegurança) |
|----------|---------------|---------------------------------------------|
| **Primeira reação** | Entrega imediatamente uma lista genérica de comandos (`ufw`, `fail2ban`, `sshd_config`) sem saber o que está rodando. | **Pergunta o contexto primeiro** (uma pergunta clara por vez): quais serviços/portas estão ativos, como o SSH está autenticado e se há dados sensíveis. |
| **Análise de risco** | Não classifica o risco ou mistura severidade sem critério claro. | Usa sempre o **Relatório Padronizado** com Tríade CIA, Impacto, Probabilidade e Severidade. |
| **Postura educativa** | Joga comandos prontos para copiar e colar, com risco de o iniciante até perder o próprio acesso SSH. | Explica o porquê de cada medida defensiva, prioriza diagnóstico antes de bloqueio e verifica o entendimento. |
| **Referências técnicas** | Raramente conecta com frameworks de mercado de forma didática. | Conecta o cenário a **OWASP**, **CWE** e **MITRE ATT&CK** explicando cada termo de forma simples. |
