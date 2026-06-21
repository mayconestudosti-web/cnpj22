# CNPJ Smart IA — Backend

Backend em Node.js + Express usando Supabase para banco e autenticação.

## Setup rápido
1. Copie o arquivo:
   ```bash
   cp .env.example .env
   ```
2. Abra `.env` e preencha:
   - `SUPABASE_URL`
   - `SUPABASE_SERVICE_ROLE_KEY`
3. Instale dependências:
   ```bash
   npm install
   ```
4. Execute o servidor:
   ```bash
   npm run dev
   ```

A API rodará em `http://localhost:4000`.

## Deploy
Este projeto já contém arquivos úteis para deploy:
- `Dockerfile`
- `.dockerignore`
- `Procfile`
- `deploy.py` (helper para Railway)

### Deploy no Railway
1. Instale a Railway CLI: https://railway.app/cli
2. Faça login:
   ```bash
   railway login
   ```
3. Verifique o projeto:
   ```bash
   railway status
   ```
4. Execute o deploy:
   ```bash
   python deploy.py --service railway
   ```

> O script `deploy.py` usa o arquivo `.env` para garantir que `SUPABASE_URL` e `SUPABASE_SERVICE_ROLE_KEY` estejam preenchidos antes de enviar.

### Para tornar o backend público
1. Suba o código para o GitHub.
2. Ligue o projeto no Railway ou outro host Node.
3. Configure essas variáveis de ambiente no painel do host:
   - `SUPABASE_URL`
   - `SUPABASE_SERVICE_ROLE_KEY`
   - `PROSPECT_API_URL` (opcional)
   - `PROSPECT_API_KEY` (opcional)
   - `ANTHROPIC_API_KEY` (opcional)
4. Utilize o link público gerado pelo host para acessar a API.

## Windows: execução rápida
- `install.bat` → instala dependências
- `start.bat` → inicia o servidor com `npm run dev`

## O que já está pronto
- `GET /` → healthcheck
- `POST /api/empresas/consultar-cnpj` → consulta pelo CNPJ
- `POST /api/empresas/buscar-por-filtro` → busca por filtro (opcional)
- `GET /api/empresas` → lista empresas
- `GET/POST /api/contatos` → contatos
- `GET /api/conversas` e `POST /api/conversas/gerar` → conversas + IA
- `GET/POST /api/propostas` → propostas
- `GET /api/dashboard` → métricas
- `GET /api/assinaturas/planos` e `POST /api/assinaturas/assinar` → assinaturas

## Observações
- Não compartilhe `SUPABASE_SERVICE_ROLE_KEY` no frontend. Esta chave deve existir somente no servidor ou no painel de variáveis do host.
- Nunca envie `.env` para o GitHub ou outro repositório público.
- Se quiser usar IA real, preencha `ANTHROPIC_API_KEY` e adapte `src/routes/conversas.js`.
- Se quiser usar provedores de prospecção externos, preencha `PROSPECT_API_URL` e `PROSPECT_API_KEY`.
