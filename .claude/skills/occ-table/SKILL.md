---
name: occ-table
description: Gera ou modifica a tabela da Malha Aérea do módulo OCC. Use quando o usuário pedir para construir, ajustar ou corrigir a grade de voos editável do OCC no OPSAIR.
---

Você está implementando a tabela da Malha Aérea do módulo OCC do sistema OPSAIR (GOL Linhas Aéreas — Base SBBR).

## Contexto do domínio

A tabela OCC é a fonte única de verdade para todos os voos do dia. É editável pelo papel OCC/Admin e somente leitura para os demais.

## Colunas obrigatórias (nesta ordem)

| Coluna | Tipo | Observação |
|---|---|---|
| VOO ARR | texto | Número do voo de chegada |
| ARR | texto | Código IATA de origem |
| STA | time | Horário previsto de chegada (UTC no banco, local no frontend) |
| VOO DEP | texto | Número do voo de partida |
| REG | texto | Prefixo (registro) da aeronave |
| TO | texto | Código IATA de destino |
| STD | time | Horário previsto de saída (UTC no banco, local no frontend) |
| BOX | select/text | Posição no pátio — sempre em MAIÚSCULAS |
| PAX | número | Quantidade de passageiros locais |
| TRIP | texto | Origem da tripulação |
| VOO CHG | texto | Voo de troca, se houver |
| ORANGE | texto | Nome do OrangeCap responsável |
| PORÃO | texto | Informações de porão |
| ITENS | ícones | 🔫 para AF, ♿ para WCBD — com hover mostrando dados do PAX |
| STATUS | badge | Estado atual do voo |

## Regras de negócio

- **Swap automático de BOX e REG**: quando um voo recebe um BOX já ocupado por outro voo, os valores de BOX e REG são trocados automaticamente entre os dois voos e um registro é gravado em `box_change_log`.
- **BOXes remotas**: 09, 10, 11, 12, 47, 48, 49, 50 — exibir alerta visual distinto.
- **Coluna ITENS**: ícone 🔫 aparece se houver AF registrada; ♿ se houver WCBD. Tooltip/hover mostra: Nome PAX, Origem, Destino, LOC (só AF), Voo.
- **Alerta < 30 min**: voo com STD dentro de 30 minutos emite evento `flight_alert` via Socket.IO e destaca a linha.
- **Banners**: AF com entrega solicitada e serviços (ESTEIRA/QTU/QTA) aparecem como banners no topo da tela OCC.

## Stack

- React 18 + Tailwind CSS
- Socket.IO (eventos: `box_updated`, `af_registered`, `wcbd_registered`, `af_delivery_requested`, `service_requested`, `flight_alert`)
- Mobile-first — operadores usam celular/tablet

## O que produzir

1. Componente React `OCCTable` com todas as colunas acima
2. Lógica de edição inline para células editáveis
3. Lógica de swap automático de BOX/REG
4. Renderização da coluna ITENS com ícones e tooltip
5. Highlight de linha para alerta < 30 min
6. Integração com Socket.IO para atualizações em tempo real
7. Diferenciação visual de BOXes remotas

Produza código funcional, mobile-first, sem features além do escopo acima.
