# OPSAIR — Padrões de Desenvolvimento

## Nomenclatura
- Banco: snake_case plural (dispatches, special_items)
- Backend: camelCase funções, PascalCase controllers
- Frontend: PascalCase componentes, camelCase hooks (useFlights)
- Constantes: UPPER_SNAKE_CASE
- Timestamps: sufixo _at (dispatched_at, arrived_at)

## Estrutura de Pastas
```
opsair/
├── frontend/
│   └── src/
│       ├── components/
│       │   ├── FlightGrid/        ← tabela OCC full-width, colunas responsivas
│       │   ├── DispatchModal/     ← modal de despacho com cards de voo (substituiu DispatchForm)
│       │   ├── TriagemTipoBar/    ← seletor TL / TX
│       │   ├── ArrivalConfirm/    ← confirmação de chegada (mutex Líder/OC)
│       │   ├── SpecialItems/      ← registro e listagem de AF e WCBD
│       │   ├── TurnoSelector/     ← seletor de turno M5 (Madrugada/Manhã/Tarde/Noite)
│       │   ├── ShiftItemCount/    ← contagem numérica de itens por turno
│       │   ├── OCCBanner/         ← banner individual com timer próprio de 15s
│       │   └── OCPanel/           ← painel OrangeCap com seletor de Operador
│       ├── pages/
│       │   ├── OCC/               ← full-width, sem max-width
│       │   ├── Triagem/           ← max-width 1280px, seletor TL/TX + botão DESPACHAR
│       │   ├── LiderVoo/          ← max-width 1280px
│       │   ├── OrangeCap/         ← max-width 1280px
│       │   └── AuxRampa/          ← max-width 1280px, seletor de turno
│       ├── hooks/
│       ├── services/
│       ├── store/
│       └── utils/
├── backend/
│   └── src/
│       ├── routes/
│       ├── controllers/
│       ├── services/
│       ├── models/
│       ├── middlewares/
│       └── sockets/
├── db/
│   ├── migrations/
│   └── seeds/
├── CLAUDE.md
├── agents.md
└── standards.md
```

## API REST
```
GET    /api/flights
PATCH  /api/flights/:id
PATCH  /api/flights/:id/box           ← swap automático de BOX/REG

GET    /api/dispatches
POST   /api/dispatches                ← body: { flight_id, trailer_number, triagem_tipo: 'TL'|'TX' }
PATCH  /api/dispatches/:id/arrive     ← body: { confirmed_by_role: 'Líder'|'OC' }

POST   /api/special-items             ← body: { type, flight_id, pax_name, origem, destino, loc, shift }
PATCH  /api/special-items/:id/request-delivery

POST   /api/service-requests          ← body: { type, flight_id, operador: 'Base'|'Conexão' }
                                        response inclui created_at para cálculo do timer no frontend
```

## Regras de Campos Removidos
- `flights.dep` não existe mais — não incluir em migrações nem em responses da API
- `dispatches.operator_id` substituído por `dispatches.triagem_tipo` ('TL' | 'TX')

## Regras de Layout (Frontend)
```
OCC  (#view-occ):  max-width: none   — 100% da viewport
M2–M5:             max-width: 1280px — centralizado com padding 20px 32px
```

## Regras de Banners OCC
- Cada `service_request` retorna `created_at` (timestamp de criação)
- Frontend calcula `remaining = 15 - (Date.now() - created_at) / 1000`
- Novos banners são inseridos no DOM sem re-renderizar existentes
- `removeBanner(id)` remove apenas o elemento específico

## Regras Gerais
- Nunca commitar .env
- Validação com zod
- Logs com winston
- Sem console.log em produção
- JWT expira em 8h (turno)
