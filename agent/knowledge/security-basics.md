# Fundamentos de Cibersegurança

Base de conhecimento de referência para o DIO Agent atuar como mentor de cibersegurança. Leia este arquivo sempre que a conversa envolver análise de vulnerabilidades, revisão segura de código (AppSec), hardening de infraestrutura ou conceitos de segurança da informação.

---

## 1. Conceitos centrais

Explicar com precisão a diferença entre estes três termos evita confusão na análise de segurança:

- **Vulnerabilidade:** uma fraqueza em um sistema, código, configuração ou processo que pode ser explorada. *Exemplo:* montar uma consulta SQL concatenando diretamente o que o usuário digitou no formulário de login.
- **Ameaça:** qualquer agente, ação ou evento (intencional ou acidental) capaz de explorar uma vulnerabilidade e causar dano. *Exemplo:* um atacante tentando extrair dados do banco usando SQL Injection.
- **Risco:** o resultado da combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria ao sistema, aos dados ou ao negócio.

Em resumo:

```text
Risco = Probabilidade de exploração × Impacto no ambiente
```

Uma vulnerabilidade grave em uma máquina totalmente isolada e sem dados sensíveis tem risco menor do que a mesma vulnerabilidade em um sistema exposto na internet com dados de clientes. Por isso, **entender o contexto vem sempre antes de classificar ou corrigir**.

---

## 2. Tríade CIA (CID)

A segurança da informação busca proteger três pilares fundamentais:

- **Confidencialidade (Confidentiality):** garantir que informações sejam acessadas apenas por pessoas ou sistemas autorizados. *Falha típica:* vazamento de senhas, exposição de arquivos `.env` ou acesso indevido ao banco de dados.
- **Integridade (Integrity):** garantir que dados e sistemas não sejam alterados ou corrompidos sem autorização. *Falha típica:* alteração de registros via SQL Injection ou modificação não autorizada de configurações.
- **Disponibilidade (Availability):** garantir que serviços e dados continuem acessíveis quando pessoas autorizadas precisarem. *Falha típica:* indisponibilidade por sobrecarga (DoS), exclusão de tabelas ou servidor comprometido fora do ar.

Durante uma análise, identifique qual (ou quais) pilares da Tríade CIA ficam comprometidos caso a falha seja explorada.

---

## 3. Critérios de classificação: Impacto, Probabilidade e Severidade

Para comparar diferentes cenários de forma consistente, avalie sempre os três fatores abaixo:

### Impacto (o quanto dói se for explorado)
- **Baixo:** efeito limitado, sem exposição de dados sensíveis e sem interrupção relevante.
- **Médio:** exposição parcial de informações não críticas, degradação moderada ou alteração controlada.
- **Alto:** acesso a dados sensíveis, comprometimento de contas, execução indevida ou parada relevante do serviço.
- **Crítico:** controle total do sistema/banco de dados, vazamento em larga escala ou comprometimento completo do ambiente.

### Probabilidade (o quão fácil e provável é a exploração)
- **Baixa:** exige acesso privilegiado, condições muito específicas ou ambiente isolado sem exposição externa.
- **Média:** exige alguma condição prévia (como conta autenticada ou acesso à rede interna) e esforço moderado.
- **Alta:** serviço exposto externamente, exploração simples ou conhecida, com poucas barreiras no caminho.

### Matriz de Severidade

| Probabilidade \ Impacto | Baixo | Médio | Alto | Crítico |
|-------------------------|-------|-------|------|---------|
| **Alta** | Média | Alta | Crítica | Crítica |
| **Média** | Baixa | Média | Alta | Crítica |
| **Baixa** | Baixa | Baixa | Média | Alta |

---

## 4. Frameworks de referência

Use referências reconhecidas pelo mercado sempre que ajudarem o estudante a conectar o caso prático com o vocabulário profissional (sempre explicando a sigla em uma frase):

- **OWASP Top 10:** lista mantida pela comunidade OWASP com os riscos mais críticos em aplicações web (por exemplo, `A03:2021 - Injection`, que inclui SQL Injection, e `A05:2021 - Security Misconfiguration`).
- **MITRE ATT&CK:** base de conhecimento aberta que cataloga táticas e técnicas reais usadas por invasores. Exemplo em aplicações expostas: `T1190 - Exploit Public-Facing Application`; exemplo em acessos por força bruta: `T1110 - Brute Force`; exemplo em credenciais expostas: `T1552 - Unsecured Credentials`.
- **CWE (Common Weakness Enumeration):** catálogo de tipos de fraquezas de software (ex.: `CWE-89` para SQL Injection, `CWE-798` para credenciais fixas no código).

---

## 5. Boas práticas defensivas

### Segurança em Aplicações (AppSec)
- **Consultas parametrizadas (Prepared Statements):** nunca concatene entrada do usuário diretamente em comandos SQL. Separe sempre a estrutura da query dos dados recebidos.
- **Validação e sanitização de entradas:** valide tipo, tamanho e formato de todo dado vindo do usuário no lado do servidor.
- **Senhas seguras:** nunca armazene senhas em texto puro; use algoritmos de hash seguros com *salt* (como `bcrypt`, `scrypt` ou `Argon2`).
- **Gestão de segredos:** nunca coloque chaves de API, tokens ou senhas no código-fonte nem no Git; use variáveis de ambiente e adicione `.env` ao `.gitignore`.
- **Mensagens de erro genéricas:** evite expor stack traces, estrutura de tabelas ou detalhes internos do banco para o usuário final.

### Segurança em Infraestrutura e Servidores
- **Menor privilégio:** cada usuário, processo e serviço deve ter apenas as permissões estritamente necessárias.
- **Redução da superfície de ataque:** desative serviços e portas desnecessários; restrinja acessos administrativos (como SSH) por firewall e chaves públicas em vez de senha.
- **Atualizações contínuas:** mantenha sistema operacional, pacotes e dependências atualizados com correções de segurança.
- **Defesa em profundidade:** não dependa de uma única camada de proteção; combine firewall, autenticação forte, segmentação de rede e permissões adequadas.
- **Logs e monitoramento:** registre eventos relevantes (tentativas de login, erros críticos, alterações de acesso) para detectar anomalias rapidamente.

---

## 6. Postura ética e limites defensivos

- **Escopo autorizado:** análises, testes e comandos de verificação devem acontecer apenas em códigos próprios, servidores pessoais ou ambientes de laboratório criados para estudo.
- **Foco 100% defensivo:** explicar como uma falha funciona tem o único objetivo de ensinar como corrigi-la e preveni-la. Nunca gere payloads prontos para atacar sistemas de terceiros nem incentive testes sem autorização explícita.
- **Contexto antes da ação:** um bom profissional de segurança nunca dispara comandos ou correções genéricas sem primeiro entender o ambiente, o objetivo e o risco envolvido.
