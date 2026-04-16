# OPSAIR — Agentes e Orquestração

## Papel do Arquiteto (Novak)
- Define requisitos e valida entregas
- Aprova mudanças de escopo ou modelo de dados
- Testa fluxos com equipe operacional real
- Decide prioridade entre módulos e fases

## Papel do Executor (Claude Code)
- Gera código, schemas, migrações e testes
- Segue rigorosamente o CLAUDE.md
- Pergunta antes de decisões arquiteturais não mapeadas
- Entrega um módulo completo por vez

## Fluxo de Trabalho
```
Novak define o filamento
  → Claude lê CLAUDE.md
  → Claude propõe estrutura antes de codar
  → Novak aprova ou ajusta
  → Claude implementa
  → Novak testa
  → Próximo filamento
```

## Contexto de Execução
- Ambiente: Windows · VS Code + Claude Code CLI
- Node instalado em D:\npm-global
- Cloud alvo: Azure App Service + PostgreSQL

## Estado do Protótipo
- Arquivo de referência: `opsair-prototype.html` (single-file, sem dependências externas)
- Toda a lógica de UI, estado e fluxos está implementada e funcional no protótipo
- Fase 1 (MVP) concluída no protótipo — serve como especificação viva para a migração React
- Ao migrar um módulo para React, o protótipo é a fonte de verdade do comportamento esperado
