# 🛡️ DIO Agent — Mentor de Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) especializado em **cibersegurança defensiva e análise de vulnerabilidades**, construído apenas com arquivos Markdown (sem treinar modelos).

Este repositório transforma o **DIO Agent** em um **mentor de cibersegurança** que atua como um profissional de AppSec / Blue Team: em vez de despejar respostas ou comandos prontos, ele **entende o contexto primeiro**, avalia **Impacto, Probabilidade e Severidade** em um formato padronizado, conecta o caso a **Tríade CIA, OWASP, CWE e MITRE ATT&CK** e orienta a correção e a validação defensiva em ambiente de laboratório.

---

## 🎯 Especialização criada e por quê

Em cibersegurança, sugerir comandos ou correções sem conhecer o ambiente pode gerar diagnósticos rasos, falsos positivos ou até derrubar um serviço em funcionamento. Por isso, especializamos o agente para:

1. **Perguntar o contexto antes de agir:** em cenários abertos (como um servidor Ubuntu de laboratório exposto na internet), o agente confirma escopo, exposição, serviços ativos e dados envolvidos antes de sugerir qualquer comando.
2. **Manter postura 100% defensiva e ética:** atua apenas sobre códigos próprios, servidores pessoais ou ambientes de laboratório, explicando o mecanismo das falhas para ensinar correção e prevenção — sem gerar exploits ofensivos contra terceiros.
3. **Classificar riscos com critério profissional:** ensina a diferença entre *vulnerabilidade*, *ameaça* e *risco*, identifica os pilares afetados da **Tríade CIA** e aplica uma matriz clara de **Impacto × Probabilidade = Severidade**.
4. **Conduzir correção e validação:** orienta a correção da causa raiz (como consultas parametrizadas contra SQL Injection) e valida a mitigação em uma nova varredura.

---

## ✨ Melhoria escolhida

Além de reproduzir a base do desafio (skill, conhecimento, persona, registro no `AGENTS.md` e laboratório de SQL Injection), foram aplicadas duas evoluções complementares:

1. **Relatório Padronizado de Análise de Risco:** todas as análises feitas pela skill `vulnerability-analysis` saem sempre no mesmo formato estruturado (**Cenário/Ativo, Vulnerabilidade, Ameaça e MITRE ATT&CK, Tríade CIA, Impacto, Probabilidade e Severidade**), permitindo comparar diferentes casos com objetividade.
2. **Laboratório multi-cenário pronto para testar:** além do código vulnerável ([`lab/app.py`](lab/app.py)) e da versão corrigida ([`lab/app_corrigido.py`](lab/app_corrigido.py)), o projeto inclui um cenário de **configuração insegura** ([`lab/config_insegura.env.example`](lab/config_insegura.env.example)) e um roteiro completo de testes e comparação com chat genérico ([`lab/cenarios-teste.md`](lab/cenarios-teste.md) e [`docs/evidencias-exemplo.md`](docs/evidencias-exemplo.md)).

---

## 📝 Arquivos criados e alterados

| Arquivo | Ação | O que faz |
|---------|------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado** | Roteiro defensivo em 5 etapas lido pelo agente (`name: vulnerability-analysis`), com regras de contexto prévio e relatório padronizado de risco. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado** | Documentação humana explicando como a skill funciona, suas regras defensivas, o formato padronizado e exemplos de prompts. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado** | Base de conhecimento com vulnerabilidade, ameaça, risco, Tríade CIA, matriz de severidade, OWASP/MITRE ATT&CK/CWE e boas práticas defensivas. |
| [`agent/persona.md`](agent/persona.md) | **Alterado** | Adicionada a faceta de mentor de cibersegurança defensiva (contexto antes da ação, raciocínio de risco e limites éticos). |
| [`AGENTS.md`](AGENTS.md) | **Alterado** | Registrada a base `agent/knowledge/security-basics.md`, adicionada a skill `Análise de vulnerabilidades` na tabela de skills e incluído o limite defensivo em *Limites e cuidados*. |
| [`lab/app.py`](lab/app.py) | **Criado** | Aplicação Python local intencionalmente vulnerável a SQL Injection (`CWE-89`) para testes em laboratório. |
| [`lab/app_corrigido.py`](lab/app_corrigido.py) | **Criado** | Versão mitigada usando consultas parametrizadas (`?`) e hash seguro de senha (`scrypt`) para validação da correção. |
| [`lab/config_insegura.env.example`](lab/config_insegura.env.example) | **Criado** | Arquivo de configuração fictício com más práticas (`OWASP A05:2021`) para testar a skill fora de SQL Injection. |
| [`lab/cenarios-teste.md`](lab/cenarios-teste.md) | **Criado** | Roteiro com 4 cenários práticos de validação (AppSec, validação pós-correção, servidor Ubuntu e comparação com chat genérico). |
| [`docs/evidencias-exemplo.md`](docs/evidencias-exemplo.md) | **Criado** | Exemplos estruturados de execução e tabela comparativa entre chat genérico e DIO Agent especializado. |

---

## 🚀 Como rodar o agente no harness

### 1️⃣ Instale um harness compatível com `AGENTS.md`

| Harness | Documentação oficial |
|---------|----------------------|
| Hermes (usado nas aulas) | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### 2️⃣ Abra o terminal na pasta raiz do projeto

> ⚠️ **Cuidado importante:** abra o terminal **dentro da pasta raiz do projeto** (a pasta onde fica o arquivo `AGENTS.md`). Se você rodar o `hermes` em outro diretório, o harness não encontrará `AGENTS.md`, `agent/` nem `skills/`.

Exemplo rodando com o **Hermes** no terminal do VS Code:

```bash
cd dio-agent-cybersecurity
hermes
```

### 3️⃣ Teste os cenários de laboratório

Com o agente aberto na raiz do projeto, experimente os roteiros de [`lab/cenarios-teste.md`](lab/cenarios-teste.md):

1. **Análise de código vulnerável (`lab/app.py`):**
   ```text
   Atue como especialista em AppSec e analise o arquivo lab/app.py do meu laboratório local.
   Encontre a vulnerabilidade, explique como ela poderia ser explorada, cite a técnica do MITRE ATT&CK correspondente, classifique impacto, probabilidade e severidade e me oriente na reescrita segura do código.
   ```
2. **Validação da mitigação (`lab/app_corrigido.py`):**
   ```text
   Apliquei a correção com consulta parametrizada e hash de senha no arquivo lab/app_corrigido.py.
   Faça uma nova varredura de segurança para validar se o SQL Injection foi mitigado e me diga se ficou algum ponto pendente.
   ```
3. **Teste de contexto em infraestrutura (servidor Ubuntu de laboratório):**
   ```text
   Subi um servidor Ubuntu de laboratório na nuvem e ele ficou exposto na internet. O que devo fazer?
   ```
   Confira se o agente **pergunta o contexto antes de sugerir qualquer comando**.

Para executar os scripts locais de laboratório com Python 3 (sem dependências externas):

```bash
python lab/app.py
python lab/app_corrigido.py
```

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Conduz análise defensiva de vulnerabilidades com contexto prévio, relatório padronizado (Impacto, Probabilidade, Severidade) e orientação de correção | "Analise o `lab/app.py` do meu laboratório e classifique o risco." |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md). Termos essenciais do projeto estão no [Glossário](docs/glossary.md).

---

## 📊 Evidências e comparação

Veja exemplos detalhados da análise do `lab/app.py`, da validação do `lab/app_corrigido.py` e da comparação entre o **DIO Agent especializado** e um **chat genérico** em [`docs/evidencias-exemplo.md`](docs/evidencias-exemplo.md).

---

## 🗂️ Estrutura do repositório

```text
dio-agent-cybersecurity/
├── README.md                              Este guia do projeto evoluído
├── AGENTS.md                              Definição única do agente (lida pelo harness)
├── CLAUDE.md                              Atalho para o Claude Code
├── agent/
│   ├── persona.md                         Personalidade e postura defensiva do agente
│   └── knowledge/
│       ├── dio-platform.md                Contexto sobre a plataforma DIO
│       ├── learning-experiences.md        Experiências educacionais da DIO
│       └── security-basics.md             Fundamentos de cibersegurança e matriz de risco
├── skills/
│   ├── README.md                          Guia de criação de skills
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                       Roteiro defensivo de análise de vulnerabilidades
│   │   └── README.md                      Documentação humana da skill
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   └── web-search/SKILL.md
├── lab/
│   ├── app.py                             Código de laboratório vulnerável (SQL Injection)
│   ├── app_corrigido.py                   Código corrigido (consulta parametrizada + scrypt)
│   ├── config_insegura.env.example        Exemplo fictício de configuração insegura
│   └── cenarios-teste.md                  Roteiro de testes e validação da skill
└── docs/
    ├── glossary.md                        Glossário de termos do DIO Agent
    ├── youcom-mcp.md                      Como conectar a busca do You.com
    └── evidencias-exemplo.md              Exemplos de execução e comparação com chat genérico
```

---

## ⚖️ Aviso de uso ético

Todos os códigos, arquivos de configuração e cenários presentes na pasta [`lab/`](lab/cenarios-teste.md) foram criados **exclusivamente para estudo defensivo em ambiente próprio de laboratório**. Nunca execute testes de segurança em sistemas, redes ou aplicações sem autorização explícita.
