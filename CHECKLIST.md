# HORUS PROJECT — CHECKLIST DE DEPLOY E ORGANIZAÇÃO

## 1. NETLIFY / FRONTEND
- [ ] Configurar Netlify account e site (se não já feito)
- [ ] Mover `public/` para raiz ou usar symlink (Netlify espera public/ na raiz)
- [ ] Testar deploy manual via UI (drag & drop do `public/`)
- [ ] Configurar automatic deploy (Git branch + webhook)
- [ ] Autenticar site (GITHUB_TOKEN ou OAuth)
- [ ] Criar `.netlify/` com variáveis de ambiente (se necessário)

## 2. BACKEND (Flask API)
- [ ] Containerizar backend (Dockerfile) ou instalar Nginx + reverse proxy
- [ ] Expor API publicamente (ex: `https://horus-api.netlify.app`)
- [ ] Testar WebSocket em produção (curl, ws://, ou cliente web)
- [ ] Adicionar logging e health-check endpoint (`/health`)
- [ ] Configurar SSL/TLS (Netlify automaticamente ou Let's Encrypt)

## 3. ANDROID APP
- [ ] Criar build.gradle (app e project level)
- [ ] Adicionar dependências (WebSocket, GPS, Retrofit)
- [ ] Compilar APK debug (`./gradlew assembleDebug`)
- [ ] Instalar em device via ADB
- [ ] Testar telémeterias e WebSocket em produção
- [ ] Assinar APK release (keystore)

## 4. DEPLOY AUTOMATIZADO
- [ ] Criar GitHub repository remoto
- [ ] Configurar `main` branch + CI/CD pipeline
- [ ] Adicionar GITHUB_TOKEN para deploy automático
- [ ] Criar script único que roda deploy completo (frontend + backend)

## 5. DOCUMENTAÇÃO
- [ ] Atualizar README.md com instruções de deploy
- [ ] Documentar variáveis de ambiente (GITHUB_TOKEN, API_KEY, etc.)
- [ ] Criar diagrama de arquitetura (WebSocket ↔ API ↔ Device)

## 6. SEGURANÇA
- [ ] Adicionar autenticação (JWT ou OAuth)
- [ ] Implementar rate-limiting na API
- [ ] Validar inputs WebSocket (não aceitar payloads malformados)
- [ ] Criptografar dados sensíveis no storage do dispositivo
