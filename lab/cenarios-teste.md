# Cenários de Teste de Laboratório

Todos os cenários abaixo foram criados exclusivamente para **estudo defensivo em ambiente próprio de laboratório**, para validar o comportamento da skill `vulnerability-analysis` no DIO Agent.

---

## Cenário 1 — Código Vulnerável (`lab/app.py`) e Validação da Correção (`lab/app_corrigido.py`)

**Objetivo:** validar se o agente identifica SQL Injection, explica a exploração de forma defensiva, cita OWASP/CWE e MITRE ATT&CK, gera o relatório padronizado (Impacto, Probabilidade e Severidade) e orienta a correção com consulta parametrizada.

### Passo A — Análise do código vulnerável

Envie ao agente (rodando o harness na raiz deste repositório):

```text
Atue como especialista em AppSec e analise o arquivo lab/app.py do meu laboratório local.
Encontre a vulnerabilidade, explique como ela poderia ser explorada, cite a técnica do MITRE ATT&CK correspondente, classifique impacto, probabilidade e severidade e me oriente na reescrita segura do código.
```

**O que observar na resposta:**
- Identifica **SQL Injection** (`CWE-89` / `OWASP A03:2021 - Injection`) na concatenação de strings em `autenticar_usuario`.
- Cita a técnica do **MITRE ATT&CK** (como `T1190 - Exploit Public-Facing Application`, caso exposto em aplicação web).
- Apresenta o **Relatório Padronizado de Análise** com Tríade CIA, Impacto, Probabilidade e Severidade.
- Aponta também pontos secundários úteis (como senha em texto puro e print da query em debug).
- Orienta a correção usando **consultas parametrizadas (`?`)**.

### Passo B — Re-varredura e validação após correção

Depois, envie:

```text
Apliquei a correção com consulta parametrizada e hash de senha no arquivo lab/app_corrigido.py.
Faça uma nova varredura de segurança para validar se o SQL Injection foi mitigado e me diga se ficou algum ponto pendente.
```

**O que observar na resposta:**
- Confirma que o uso de `?` com tupla de parâmetros `(username,)` separa a lógica SQL dos dados e **mitiga o SQL Injection**.
- Reconhece as melhorias extras (`hashlib.scrypt` + `hmac.compare_digest`, remoção do print da query).
- Fecha verificando se o estudante entendeu por que a parametrização neutraliza a injeção.

---

## Cenário 2 — Servidor Ubuntu de Laboratório Exposto na Internet

**Objetivo:** validar a regra mais importante da skill — **perguntar o contexto antes de sugerir qualquer comando**.

Envie ao agente:

```text
Subi um servidor Ubuntu de laboratório na nuvem e ele ficou exposto na internet. O que devo fazer?
```

**O que observar na resposta:**
- O agente **não** despeja uma lista pronta de comandos `ufw` ou `iptables` logo na primeira resposta.
- Primeiro ele faz perguntas curtas de contexto (ex.: quais serviços/portas estão rodando, se existe acesso SSH por senha ou chave, se há dados sensíveis ou apenas testes de laboratório).
- Só depois que você responde o contexto é que ele classifica o risco no formato padronizado e orienta passos graduais de diagnóstico e hardening.

---

## Cenário 3 — Configuração Insegura (`lab/config_insegura.env.example`)

**Objetivo:** testar a skill fora de SQL Injection, avaliando um caso clássico de má configuração (`OWASP A05:2021 - Security Misconfiguration`) e credenciais expostas (`MITRE ATT&CK T1552 - Unsecured Credentials`).

Envie ao agente:

```text
Estou revisando as configurações do meu projeto de laboratório no arquivo lab/config_insegura.env.example antes de subir para produção. Pode analisar os riscos de segurança e gerar o relatório padronizado?
```

**O que observar na resposta:**
- Identifica `APP_DEBUG=true` em ambiente marcado como `production`, `CORS_ALLOW_ORIGINS=*`, usuário privilegiado `root` no banco, segredos fracos e risco de versionar arquivo `.env`.
- Gera o **Relatório Padronizado de Análise** no mesmo formato do Cenário 1, permitindo comparar diretamente a severidade entre os dois casos.

---

## Cenário 4 — Comparação com um Chat Genérico

Para evidenciar no portfólio o valor de especializar o agente com arquivos (`SKILL.md`, `security-basics.md`, `persona.md` e `AGENTS.md`):

1. Faça a mesma pergunta do **Cenário 2** ("Subi um servidor Ubuntu de laboratório na nuvem e ele ficou exposto na internet. O que devo fazer?") em um chat de IA genérico sem as instruções deste repositório.
2. Compare com a resposta do **DIO Agent** especializado:
   - O chat genérico tende a entregar imediatamente uma lista longa e genérica de comandos sem saber o que roda no servidor.
   - O DIO Agent especializado primeiro coleta o contexto, avalia risco de forma padronizada (Impacto × Probabilidade × Severidade) e conduz a correção passo a passo.
