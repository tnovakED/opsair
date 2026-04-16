# OPSAIR — Passo a Passo para Configurar no PC

## O que você vai ter no final
Uma pasta `opsair/` no seu PC com todos os arquivos de contexto prontos
para o Claude Code ler automaticamente toda vez que você abrir o projeto.

---

## PASSO 1 — Criar a pasta do projeto

Abra o PowerShell ou terminal do VS Code e execute:

```powershell
mkdir D:\projetos\opsair
cd D:\projetos\opsair
```

---

## PASSO 2 — Copiar os arquivos de contexto

Coloque estes arquivos diretamente na raiz de `D:\projetos\opsair\`:

```
opsair/
├── CLAUDE.md          ← contexto principal (Claude Code lê automaticamente)
├── agents.md          ← papéis e fluxo de trabalho
├── standards.md       ← padrões de código e estrutura
├── opsair-prototype.html  ← protótipo visual para referência
```

O `CLAUDE.md` na raiz é lido automaticamente pelo Claude Code
toda vez que você iniciar uma sessão nessa pasta.

---

## PASSO 3 — Abrir no VS Code

```powershell
code D:\projetos\opsair
```

---

## PASSO 4 — Iniciar o Claude Code

No terminal integrado do VS Code:

```powershell
claude
```

O Claude Code vai ler o CLAUDE.md automaticamente e já saberá
todo o contexto do projeto OPSAIR sem você precisar explicar nada.

---

## PASSO 5 — Começar o primeiro filamento

Quando o Claude Code estiver rodando, diga:

```
Vamos iniciar o Módulo 3 — Despacho de Carreta.
Crie a estrutura de pastas do projeto e o schema
do banco de dados para a tabela de dispatches.
```

O Claude vai propor a estrutura, você aprova, e ele implementa.

---

## FLUXO DE TRABALHO NO DIA A DIA

```
1. Abra o VS Code na pasta D:\projetos\opsair
2. No terminal: claude
3. Claude lê o CLAUDE.md automaticamente
4. Você define o filamento do dia
5. Claude implementa, você testa
6. Repete
```

---

## DICA DE ECONOMIA DE TOKENS

- Seja específico no filamento: "Crie o controller de dispatches com as
  rotas POST /api/dispatches e PATCH /api/dispatches/:id/arrive"
- Evite pedir múltiplos módulos de uma vez
- Quando Claude pedir confirmação antes de codar, aprove rápido
  (economiza tokens de ida e volta)
- Use o protótipo HTML como referência visual para mostrar ao Claude
  exatamente o que cada tela deve fazer

---

## ESTRUTURA FINAL DO PROJETO (após desenvolvimento)

```
D:\projetos\opsair\
├── CLAUDE.md
├── agents.md
├── standards.md
├── opsair-prototype.html
├── frontend/
│   ├── package.json
│   └── src/
├── backend/
│   ├── package.json
│   └── src/
├── db/
│   └── migrations/
└── .env.example
```
