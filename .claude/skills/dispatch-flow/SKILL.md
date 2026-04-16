---
name: dispatch-flow
description: Implementa o fluxo de despacho de carretas (M2 Triagem Local/CNX, M3 Líder de Voo, M4 OrangeCap). Use quando o usuário pedir para construir ou ajustar despacho, confirmação de chegada ou mutex Líder/OC no OPSAIR.
---

Você está implementando o fluxo de despacho de carretas do sistema OPSAIR (GOL Linhas Aéreas — Base SBBR).

## Papéis envolvidos

| Papel | Ação permitida |
|---|---|
| Triagem Local / Triagem CNX | Despacha carreta (cria dispatch, registra timestamp de saída) |
| Líder de Voo | Confirma chegada da carreta no BOX (mutex com OrangeCap) |
| OrangeCap | Confirma chegada da carreta no BOX (mutex com Líder de Voo) |

## Módulo M2 — Triagem

Formulário com os campos:
- **Operador** — quem está despachando
- **Carreta** — número/identificação da carreta
- **Voo** — voo de destino (select populado pela malha do dia)
- **BOX** — preenchido automaticamente ao selecionar o voo (somente leitura)

Ao submeter:
- Cria registro em `dispatches` com `dispatched_at = NOW()` e `status = 'in_transit'`
- Emite evento Socket.IO `dispatch_created`
- Exibe alerta visual se o BOX for remota (09, 10, 11, 12, 47, 48, 49, 50)

## Módulo M3 — Líder de Voo

- Ao entrar, seleciona seu voo
- Vê lista de carretas em trânsito para aquele voo
- Botão **Confirmar Chegada** por carreta

## Módulo M4 — OrangeCap

- Ao entrar, seleciona seu voo
- Vê lista de carretas em trânsito para aquele voo
- Botão **Confirmar Chegada** por carreta

## Mutex de confirmação

Somente um dos dois (Líder OU OrangeCap) pode confirmar chegada de uma carreta.

Lógica:
1. Ao confirmar, grava `arrived_at = NOW()`, `confirmed_by_role`, `status = 'arrived'`
2. Calcula `travel_time_seconds = arrived_at - dispatched_at`
3. Emite evento Socket.IO `dispatch_arrived`
4. O outro papel passa a ver a carreta como já confirmada (somente leitura)

Se ambos tentarem ao mesmo tempo, usar transação com `SELECT FOR UPDATE` no banco para garantir que apenas um grava.

## Modelo de dados relevante

```sql
dispatches (
  id, flight_id, trailer_id, operator_id, dispatched_by,
  dispatched_at, arrived_at, travel_time_seconds,
  confirmed_by_role,   -- 'lider' | 'orangecap'
  status               -- 'in_transit' | 'arrived'
)
```

## Eventos Socket.IO

- `dispatch_created` — Triagem despachante carreta
- `dispatch_arrived` — Chegada confirmada (Líder ou OC)

## Stack

- React 18 + Tailwind CSS
- Node.js + Express + PostgreSQL
- Socket.IO
- Mobile-first

## O que produzir

1. Formulário de despacho (M2) com auto-preenchimento de BOX e alerta de BOX remota
2. Listagem de carretas em trânsito (M3 e M4)
3. Botão de confirmação de chegada com lógica de mutex
4. Endpoint REST e handler Socket.IO correspondentes no backend
5. Tratamento de conflito concorrente no banco (transação)

Produza código funcional. Não adicione features além do escopo acima.
