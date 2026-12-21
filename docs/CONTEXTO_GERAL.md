# VETOR — Contexto Geral do Projeto

**Documento:** Contexto Geral e Regras do Sistema  
**Versão:** 1.0  
**Status:** Em desenvolvimento  
**Projeto:** Vetor

---

## 1. Visão geral

O Vetor é um sistema web destinado ao gerenciamento, acompanhamento e validação de demandas entre analistas e desenvolvedores.

Seu objetivo é centralizar as solicitações de desenvolvimento, organizar prioridades, documentar regras de negócio, acompanhar o andamento das implementações e permitir que os analistas validem as soluções entregues.

O sistema deverá proporcionar rastreabilidade completa do ciclo de vida de uma demanda, desde sua abertura até sua aprovação final.

Um dos principais diferenciais será o controle de versões das regras de negócio, permitindo que alterações realizadas durante a validação sejam identificadas e comparadas visualmente.

## 2. Objetivos

- Centralizar as demandas de desenvolvimento.
- Organizar solicitações por prioridade.
- Permitir que uma demanda contenha vários tópicos.
- Padronizar a descrição dos requisitos e regras de negócio.
- Facilitar a comunicação entre analistas e desenvolvedores.
- Acompanhar o ciclo de desenvolvimento e validação.
- Registrar alterações realizadas durante os testes.
- Manter histórico das versões das regras de negócio.
- Garantir rastreabilidade das decisões e aprovações.
- Evitar perda de informações durante o processo de desenvolvimento.

## 3. Perfis de usuários

### 3.1 Analista

Responsável por:

- Criar demandas.
- Descrever problemas e necessidades.
- Cadastrar múltiplos tópicos em uma demanda.
- Definir prioridades.
- Descrever regras de negócio.
- Acompanhar o desenvolvimento.
- Realizar testes nas soluções entregues.
- Alterar ou complementar regras de negócio durante a validação.
- Solicitar correções.
- Aprovar ou rejeitar uma entrega, conforme o fluxo definido.

### 3.2 Desenvolvedor

Responsável por:

- Visualizar demandas recebidas.
- Analisar requisitos.
- Assumir demandas.
- Atualizar o andamento do desenvolvimento.
- Implementar soluções.
- Registrar observações técnicas.
- Encaminhar a demanda para validação.
- Receber solicitações de ajustes.
- Implementar alterações solicitadas pelo analista.

### 3.3 Administrador

Perfil previsto para administração do sistema.

Responsabilidades sugeridas:

- Gerenciar usuários.
- Gerenciar permissões.
- Administrar parâmetros e configurações.
- Consultar todas as demandas.
- Acompanhar indicadores gerais.

## 4. Conceito de demanda

Uma demanda representa uma solicitação de desenvolvimento ou melhoria.

Cada demanda deverá possuir, inicialmente:

- Identificador único.
- Título.
- Descrição geral.
- Analista solicitante.
- Desenvolvedor responsável.
- Data de abertura.
- Prioridade.
- Status.
- Prazo previsto, quando aplicável.
- Lista de tópicos.
- Histórico de movimentações.

### 4.1 Tópicos

Uma demanda poderá conter vários tópicos independentes.

Cada tópico deverá permitir:

- Título.
- Descrição.
- Regra de negócio.
- Prioridade.
- Critérios de aceite.
- Observações.
- Status individual, caso essa funcionalidade seja aprovada.

A demanda deverá permitir acompanhar o conjunto de tópicos e suas respectivas evoluções.

## 5. Prioridades

O sistema deverá possuir classificação de prioridade.

Classificações inicialmente propostas:

- Crítica.
- Alta.
- Média.
- Baixa.

A prioridade deverá auxiliar na organização da fila de desenvolvimento.

## 6. Fluxo de vida da demanda

O fluxo principal será:

1. **Rascunho:** demanda em elaboração pelo analista.
2. **Aberta:** demanda enviada para desenvolvimento.
3. **Em análise:** desenvolvedor avaliando a solicitação.
4. **Em desenvolvimento:** implementação da solução.
5. **Em validação:** solução disponibilizada ao analista.
6. **Aguardando ajustes:** analista identificou problemas ou alterações necessárias.
7. **Em desenvolvimento novamente:** desenvolvedor trabalhando nos ajustes.
8. **Aprovada:** analista aprovou a solução.
9. **Encerrada:** demanda concluída.

Os status definitivos, transições permitidas e regras para cancelamento ou suspensão serão definidos durante a especificação funcional.

## 7. Regras de negócio

### 7.1 Criação de demandas

- Uma demanda deverá possuir um analista responsável.
- Uma demanda poderá possuir vários tópicos.
- Cada tópico poderá possuir sua própria descrição e regra de negócio.
- A demanda deverá possuir prioridade.
- O envio para desenvolvimento deverá registrar a data e o responsável pelo envio.

### 7.2 Desenvolvimento

- O desenvolvedor deverá conseguir visualizar as informações da demanda.
- As informações originais deverão permanecer disponíveis durante o desenvolvimento.
- O desenvolvedor poderá registrar observações técnicas.
- A entrega deverá ser encaminhada formalmente para validação.

### 7.3 Validação

- O analista deverá conseguir consultar a solução disponibilizada.
- O analista poderá aprovar a entrega.
- O analista poderá solicitar ajustes.
- O analista poderá alterar ou complementar as regras de negócio durante os testes.
- As alterações deverão ficar registradas no histórico.

## 8. Controle de versões das regras de negócio

Esta será uma das funcionalidades centrais do Vetor.

As regras de negócio deverão possuir controle de versões.

### 8.1 Princípios

- A regra original nunca deverá ser sobrescrita ou perdida.
- Cada alteração deverá gerar uma nova versão.
- Cada versão deverá possuir autor e data de criação.
- Deverá ser possível identificar o que foi adicionado, removido ou modificado.
- Deverá ser possível consultar versões anteriores.
- O histórico deverá permanecer vinculado à demanda e ao tópico correspondente.

### 8.2 Comparação visual

O sistema deverá permitir comparar duas versões de uma regra.

A interface deverá destacar:

- Texto removido.
- Texto adicionado.
- Texto alterado.
- Identificação da versão original.
- Identificação da nova versão.
- Responsável pela alteração.
- Data da alteração.
- Justificativa, quando informada.

### 8.3 Exemplo

**Versão 1 — Original**

O sistema deverá permitir o cadastro quando o CPF estiver preenchido.

**Versão 2 — Alterada**

O sistema deverá permitir o cadastro somente quando o CPF estiver preenchido e possuir 11 dígitos.

A comparação deverá destacar a inclusão da exigência de validação dos 11 dígitos.

### 8.4 Integridade do histórico

As versões deverão ser preservadas.

Não deverá existir edição destrutiva de versões anteriores.

Uma nova alteração deverá sempre gerar um novo registro histórico.

## 9. Histórico e rastreabilidade

O sistema deverá manter registros de eventos relevantes:

- Criação da demanda.
- Alteração de informações.
- Mudança de prioridade.
- Atribuição de desenvolvedor.
- Alterações de status.
- Envio para validação.
- Solicitação de ajustes.
- Alteração de regras de negócio.
- Aprovação.
- Encerramento.

Cada evento deverá registrar, quando aplicável:

- Usuário responsável.
- Data e horário.
- Tipo de evento.
- Informações relacionadas à alteração.

## 10. Arquitetura tecnológica

### Backend

- Python.
- Django.
- Django REST Framework.
- API REST.
- PostgreSQL.
- Autenticação e autorização por perfil.
- Documentação da API.

### Frontend

- React.
- TypeScript.
- Vite.
- Comunicação com a API REST.
- Interface responsiva.

### Organização

O backend e o frontend serão aplicações separadas, mantendo responsabilidades independentes.

O backend será responsável pelas regras de negócio, persistência, autenticação e disponibilização dos dados.

O frontend será responsável pela interface, navegação e interação dos usuários.

## 11. Princípios de desenvolvimento

- Código organizado e modular.
- Separação de responsabilidades.
- Regras de negócio concentradas no backend.
- Validações também no frontend para melhorar a experiência.
- Segurança no controle de acesso.
- Histórico confiável e imutável.
- Reutilização de componentes.
- Padronização de nomenclaturas.
- Versionamento do código com Git.
- Testes automatizados.
- Documentação das funcionalidades.

## 12. Requisitos não funcionais

O Vetor deverá considerar:

- Segurança das informações.
- Controle de acesso por usuário e perfil.
- Integridade dos dados.
- Rastreabilidade das operações.
- Facilidade de manutenção.
- Escalabilidade.
- Interface intuitiva.
- Responsividade.
- Desempenho adequado.
- Backup e recuperação de dados.

## 13. Funcionalidades previstas

1. Autenticação.
2. Gerenciamento de usuários.
3. Controle de permissões.
4. Dashboard.
5. Cadastro de demandas.
6. Cadastro de tópicos.
7. Priorização.
8. Fila de desenvolvimento.
9. Atribuição de desenvolvedores.
10. Atualização de status.
11. Registro de observações.
12. Entrega para validação.
13. Validação pelo analista.
14. Solicitação de ajustes.
15. Controle de versões das regras de negócio.
16. Comparação visual de versões.
17. Histórico de movimentações.
18. Notificações.
19. Pesquisa e filtros.
20. Relatórios e indicadores.

## 14. Decisões ainda pendentes

Os itens abaixo precisam ser discutidos e aprovados antes de serem considerados regras definitivas:

- Se uma demanda poderá ser atribuída a mais de um desenvolvedor.
- Se cada tópico terá prioridade independente.
- Se os tópicos poderão ser entregues parcialmente.
- Se haverá prazo e SLA.
- Se o analista poderá cancelar uma demanda após o início do desenvolvimento.
- Se uma demanda aprovada poderá ser reaberta.
- Se haverá anexos e comentários.
- Se haverá notificações por e-mail.
- Se haverá múltiplos ambientes de validação.
- Se a aprovação será por demanda ou também por tópico.
- Como será o tratamento de alterações nas regras depois da aprovação.

## 15. Diretriz principal do projeto

O Vetor deverá funcionar como uma ferramenta de gestão de demandas e também como um histórico vivo das decisões de negócio.

O sistema não deverá registrar apenas o que foi solicitado e desenvolvido, mas também como os requisitos evoluíram, quais alterações foram realizadas e quem foi responsável por cada decisão.

A rastreabilidade e o controle de versões serão princípios fundamentais de toda a arquitetura.
