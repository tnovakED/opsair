# OPSAIR — Sistema de Gestão de Malha Aérea e Operação de Pátio
## Arquivo Diretivo Principal (CLAUDE.md)

---

## 1. IDENTIDADE DO PROJETO

**Nome:** OPSAIR
**Empresa:** GOL Linhas Aéreas — Base SBBR (Brasília)
**Objetivo:** Centralizar malha aérea, gestão de BOXes, rastreio de carretas e itens especiais em tempo real.
**Arquiteto:** Novak
**Stack alvo:** React + Node.js + PostgreSQL + Socket.IO · Deploy Azure App Service

---

## 2. VOCABULÁRIO DO DOMÍNIO

| Termo | Significado |
|---|---|
| BOX | Posição no pátio onde a aeronave é alocada |
| Malha Aérea | Grade de todos os voos do dia |
| Carreta | Veículo de transporte de bagagem/carga |
| Despacho | Envio de carreta da triagem ao BOX |
| Triagem Local | Setor de bagagem local |
| Triagem CNX | Setor de conexões |
| Líder de Voo | Responsável pela operação no BOX |
| Op. de Trator | Condutor da carreta |
| OrangeCap | Supervisor de pátio — confirma chegada |
| Auxiliar de Rampa | Consulta e registra AF, WCBD e serviços |
| OCC | Centro de controle — fonte única de verdade |
| AF | Arma de Fogo — item especial com PAX |
| WCBD | Cadeira de Rodas com Bateria Seca |
| ESTEIRA | Solicitação de esteira de bagagem |
| QTU | Solicitação de serviço de cano de esgoto |
| QTA | Solicitação de serviço de torneira |
| TRIP | Origem da tripulação do voo |
| REG | Prefixo (registro) da aeronave |
| ARR | Código IATA de origem |
| TO | Código IATA de destino |
| STA | Horário previsto de chegada |
| STD | Horário previsto de saída |
| LOC | Localizador do passageiro |
| PAX | Passageiro |

---

## 3. MÓDULOS DO SISTEMA

### M1 — OCC (Malha Aérea)
- Tabela full-width (ocupa 100% da tela), colunas responsivas sem largura mínima fixa
- Grupos de colunas: **CHEGADA** (VOO · ARR · STA) · **SAÍDA** (VOO · REG · TO · STD) · **OPERAÇÃO** (BOX · PAX · TRIP · ORANGE · PORÃO) · **SERVIÇOS** (ícones) · **STATUS** (dropdown)
- Coluna **SERVIÇOS**: ícones AF (arma) e WCBD (♿) com tooltip hover + ícones de serviços solicitados (ESTEIRA/QTU/QTA) com contador
- Coluna **STATUS**: dropdown AGUARDANDO / EM OPERAÇÃO / CONCLUÍDO / ATRASADO com timestamp
- Swap automático de BOX e REG quando há conflito de valor
- Banners de notificação: cada serviço solicitado gera banner independente com timer de 15s próprio (novos banners não resetam os existentes)
- BOXes remotas: 09, 10, 11, 12, 47, 48, 49, 50

### M2 — Triagem
- Seletor de tipo no topo: **TL** (Triagem Local) ou **TX** (Triagem Conexão) — registrado em cada despacho
- Botão **DESPACHAR** abre modal com cards de voos ativos
- Cada card exibe: número do voo, rota BSB→TO, BOX, badge RMT se remoto, 3 campos de carreta (não obrigatórios)
- Botão **OK** por card: marca card como conferido visualmente (verde)
- Botão **ENCERRADO** por card: esmaece o card mas mantém inputs ativos para novos envios
- Botão **ENVIAR** geral: despacha todas as carretas preenchidas nos cards ativos, fecha modal
- Cada carreta preenchida gera um registro de despacho individual com timestamp

### M3 — Líder de Voo
- Seleciona seu voo ao entrar
- Vê carretas em trânsito do seu voo
- Pode confirmar chegada (mutex com OrangeCap)

### M4 — OrangeCap
- Seleciona seu voo ao entrar (suporta múltiplos voos simultâneos)
- Confirma chegada de carretas (mutex com Líder)
- Vê AFs registradas para o voo + botão SOLICITAR ENTREGA (todas de uma vez)
- Vê WCBD como informativo
- Painel de Solicitações de Serviço: seletor **Operador** (Base / Conexão) + botões ESTEIRA · QTU · QTA
- O operador selecionado é exibido no banner gerado no OCC e no toast

### M5 — Auxiliar de Rampa
- Seletor de **Turno** no topo: Madrugada (00–06) · Manhã (06–12) · Tarde (12–18) · Noite (18–00); turno sugerido automaticamente pela hora
- Registra AF: Nome PAX · Origem · Destino · LOC · Voo — vinculado ao turno ativo
- Registra WCBD: Nome PAX · Origem · Destino · Voo — vinculado ao turno ativo
- **Itens Registrados no Turno**: exibe apenas contagem numérica (AF: N | WCBD: N) filtrada pelo turno selecionado
- **AFs — Aguardando Entrega**: exibe pendências de **todos os turnos** de forma unificada (sem filtro de turno)

---

## 4. FLUXOS DE DADOS

### Fluxo AF:
Aux registra AF → ícone aparece no OCC → OC vê lista → OC clica SOLICITAR ENTREGA → banner vai ao OCC + aviso aparece para o Aux

### Fluxo WCBD:
Aux registra WCBD → ícone aparece no OCC → OC vê como informativo → nenhuma ação necessária

### Fluxo ESTEIRA/QTU/QTA:
OC seleciona Operador (Base/Conexão) → clica no botão → banner independente aparece no OCC com timer de 15s próprio + operador identificado

### Fluxo Carreta:
Triagem seleciona tipo (TL/TX) → abre modal → preenche carretas nos cards de voo → clica ENVIAR → cada carreta gera despacho individual com timestamp e tipo → Líder OU OC confirmam chegada (mutex) → tempo de percurso calculado

---

## 5. PAPÉIS E PERMISSÕES

| Papel | Edita Malha | Edita BOX | Despacha | Confirma Chegada | Registra AF/WCBD | Solicita Serviços | Dashboard |
|---|---|---|---|---|---|---|---|
| OCC/Admin | ✅ | ✅ | ✅ | — | — | — | ✅ |
| Triagem Local | ❌ | ❌ | ✅ | — | — | — | — |
| Triagem CNX | ❌ | ❌ | ✅ | — | — | — | — |
| Líder de Voo | ❌ | ❌ | — | ✅ (mutex) | — | — | — |
| OrangeCap | ❌ | ❌ | — | ✅ (mutex) | — | ✅ | — |
| Aux. Rampa | ❌ | ❌ | — | — | ✅ | ✅ (ESTEIRA/QTU/QTA) | — |

---

## 6. MODELO DE DADOS

```sql
flights (
  id, voo_arr, arr, sta, voo_dep, reg, destino,
  std, box_id, pax_local, trip, voo_chg,
  orange_cap, porao, status, created_at, updated_at
  -- coluna dep removida da malha
)

boxes (
  id, box_number, is_remote, is_active
)

users (
  id, name, badge_number, role, is_active
)

trailers (
  id, trailer_number, is_active
)

dispatches (
  id, flight_id, trailer_number, triagem_tipo,  -- triagem_tipo: 'TL' | 'TX'
  dispatched_at, arrived_at, travel_time_seconds,
  confirmed_by_role, status
  -- operator_id removido: tipo TL/TX identifica a origem
)

special_items (
  id, type, flight_id, pax_name, origem, destino,
  loc, registered_by, registered_at,
  delivery_solicited, delivery_solicited_at,
  shift  -- 'madrugada' | 'manha' | 'tarde' | 'noite'
)

service_requests (
  id, type, flight_id, requested_by,
  requested_at, created_at, resolved_at,
  operador  -- 'Base' | 'Conexão'
)

box_change_log (
  id, flight_id, old_box, new_box, changed_by, changed_at
)
```

---

## 7. EVENTOS SOCKET.IO

```
box_updated          → OCC alterou BOX de um voo
dispatch_created     → Triagem despachante uma carreta
dispatch_arrived     → Líder ou OC confirmou chegada
af_registered        → Aux registrou AF
af_delivery_requested → OC solicitou entrega de AFs
wcbd_registered      → Aux registrou WCBD
service_requested    → OC solicitou ESTEIRA/QTU/QTA
flight_alert         → Voo crítico (< 30min)
```

---

## 8. STACK TÉCNICA

| Camada | Tecnologia |
|---|---|
| Frontend | React 18 + Tailwind CSS |
| Backend | Node.js + Express |
| Banco | PostgreSQL |
| Tempo real | Socket.IO |
| Auth | JWT + roles |
| Deploy | Azure App Service |
| Cache/Sessões | Azure Cache for Redis |

---

## 9. REGRAS DE DESENVOLVIMENTO

- **Português** em labels, mensagens e comentários ao usuário
- **Inglês** no código (variáveis, funções, banco)
- **BOX** sempre em maiúsculas
- **Timestamps** sempre em UTC no banco, horário local no frontend
- **Mobile-first** — operadores usam celular/tablet no pátio
- **Mutex de chegada** — quando Líder ou OC confirma, o outro não pode mais confirmar
- **Sem breaking changes** em módulos entregues sem aprovação do arquiteto
- Um módulo por vez, testado antes de integrar
- **Layout M1 (OCC)**: full-width, sem max-width — tabela ocupa 100% da viewport
- **Layout M2–M5**: container centralizado, `max-width: 1280px`, `padding: 20px 32px`
- **Banners de serviço**: cada solicitação tem timer independente de 15s; novos banners não resetam contagens existentes
- **Turnos no M5**: cada item especial registrado carrega o campo `shift`; filtro de exibição é por turno, mas AFs pendentes de entrega são sempre mostradas de todos os turnos

---

## 10. FASES

### Fase 1 — MVP (Protótipo funcional concluído)
- [x] OCC com malha editável, swap automático de BOX/REG e tabela full-width responsiva
- [x] OCC: colunas SERVIÇOS (ícones AF/WCBD/serviços) e STATUS (dropdown operacional)
- [x] Triagem: seletor TL/TX + modal de despacho com cards por voo (1–3 carretas/voo)
- [x] Triagem: status ENCERRADO por card, botão OK visual, ENVIAR geral
- [x] Líder + OC: confirmação de chegada com mutex
- [x] OrangeCap: seletor de Operador (Base/Conexão) nas solicitações de serviço
- [x] Aux. Rampa: registro de AF e WCBD com vínculo de turno (shift)
- [x] Aux. Rampa: seletor de turno (Madrugada/Manhã/Tarde/Noite) com detecção automática
- [x] Aux. Rampa: contagem numérica de itens por turno; AFs pendentes de todos os turnos
- [x] Banners OCC com timer independente por solicitação (15s) + identificação de operador
- [x] Layout centralizado M2–M5 (max-width 1280px) e full-width para M1

### Fase 2 — Integração
- [ ] Auth JWT por papel
- [ ] Socket.IO para tempo real
- [ ] Persistência em PostgreSQL (substituir localStorage)
- [ ] Painel de BOXes visual

### Fase 3 — Inteligência
- [ ] Dashboard KPIs
- [ ] Histórico e exportação por turno
- [ ] Alertas preditivos
- [ ] Relatório de turno automático
