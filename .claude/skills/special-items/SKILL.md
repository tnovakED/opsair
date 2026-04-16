---
name: special-items
description: Implementa o registro e fluxo de itens especiais AF (Arma de Fogo) e WCBD (Cadeira de Rodas com Bateria Seca) no OPSAIR. Use quando o usuário pedir para construir ou ajustar o módulo Auxiliar de Rampa ou os fluxos de AF/WCBD.
---

Você está implementando os fluxos de itens especiais do sistema OPSAIR (GOL Linhas Aéreas — Base SBBR).

## Tipos de item especial

| Sigla | Significado | Fluxo |
|---|---|---|
| AF | Arma de Fogo — item especial com PAX | Registro → ícone OCC → OC solicita entrega → banner OCC + aviso Aux |
| WCBD | Cadeira de Rodas com Bateria Seca | Registro → ícone OCC → somente informativo, nenhuma ação necessária |

---

## Módulo M5 — Auxiliar de Rampa

### Registro de AF

Formulário com os campos:
- Nome PAX
- Origem (código IATA)
- Destino (código IATA)
- LOC (localizador do passageiro)
- Voo (select populado pela malha do dia)

Ao submeter:
- Insere em `special_items` com `type = 'AF'`
- Emite Socket.IO `af_registered`
- Ícone 🔫 aparece na coluna ITENS do OCC para aquele voo

### Registro de WCBD

Formulário com os campos:
- Nome PAX
- Origem (código IATA)
- Destino (código IATA)
- Voo (select populado pela malha do dia)

Ao submeter:
- Insere em `special_items` com `type = 'WCBD'`
- Emite Socket.IO `wcbd_registered`
- Ícone ♿ aparece na coluna ITENS do OCC para aquele voo

### Lista de AFs com entrega pendente

O Aux vê uma lista de AFs onde `delivery_solicited = true` e entrega ainda não confirmada, para saber que precisa agir.

---

## Módulo M4 — OrangeCap (parte de AF)

- Vê lista de AFs registradas para o seu voo
- Botão **SOLICITAR ENTREGA** (aciona todas as AFs do voo de uma vez)

Ao clicar:
- Atualiza `delivery_solicited = true` e `delivery_solicited_at = NOW()` para todas as AFs do voo
- Emite Socket.IO `af_delivery_requested`
- Banner aparece no OCC: "AF — Entrega solicitada — Voo XXXX"
- Aviso aparece para o Aux de Rampa na sua lista de pendências

---

## Modelo de dados

```sql
special_items (
  id,
  type,                    -- 'AF' | 'WCBD'
  flight_id,
  pax_name,
  origem,
  destino,
  loc,                     -- somente AF
  registered_by,
  registered_at,
  delivery_solicited,      -- somente AF
  delivery_solicited_at    -- somente AF
)
```

---

## Eventos Socket.IO

- `af_registered` — Aux registrou AF
- `wcbd_registered` — Aux registrou WCBD
- `af_delivery_requested` — OC solicitou entrega das AFs do voo

---

## Coluna ITENS no OCC

- 🔫 aparece se houver ao menos uma AF para o voo
- ♿ aparece se houver ao menos um WCBD para o voo
- Hover/tooltip em 🔫 mostra: Nome PAX · Origem · Destino · LOC · Voo
- Hover/tooltip em ♿ mostra: Nome PAX · Origem · Destino · Voo
- Pode haver múltiplos itens por ícone — listar todos no tooltip

---

## Stack

- React 18 + Tailwind CSS
- Node.js + Express + PostgreSQL
- Socket.IO
- Mobile-first

## O que produzir

1. Formulários de registro de AF e WCBD (M5)
2. Lista de AFs com entrega pendente para o Aux
3. Lista de AFs e botão SOLICITAR ENTREGA para o OrangeCap (M4)
4. Lógica de ícones e tooltip na coluna ITENS da tabela OCC
5. Banner no OCC ao solicitar entrega
6. Endpoints REST e handlers Socket.IO no backend

Produza código funcional. Não adicione features além do escopo acima.
