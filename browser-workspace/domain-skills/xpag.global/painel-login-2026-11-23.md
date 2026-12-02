# XPag — painel xpag.global (login, 2FA, estado) — 2026-11-23

## Superfície

- Painel: `https://xpag.global/login` (SPA React; o antigo `xpag.net` não resolve).
- Perfil: `xpag` porta <PORTA> (`bash ~/.claude/bin/browsers.sh xpag`), URL do registry
  já corrigida para `/login` — o perfil em disco (`~/.agent-profiles/xpag`) é preservado.
- API usada pelo painel: `https://api.xpag.global/api/v1/…` (Sanctum, cookie de sessão).
  **A API de pagamentos é outra**: rotas na raiz do mesmo host (`/cashin`, `/balance`, …)
  com `X-Client-Id`/`X-Client-Secret`.

## Formulário de login (verificado 2026-11-23)

1. `input` "Email ou usuário" + `input` "Senha" + botão **Entrar**. Sem "lembrar acesso".
2. Passo 2: `input[name=two_factor_code]`, placeholder "6 dígitos ou um código de
   recuperação", `maxlength=11`, botão **Verificar**; link "Trocar" volta ao passo 1.
3. Submit = `POST https://api.xpag.global/api/v1/auth/login/2fa`.
   - `200` → sessão + redirect pro painel.
   - `422 {"message":"Código inválido.","two_factor_token":"…"}` → código errado/expirado.
   - O `two_factor_token` é estado do desafio, não credencial.

CI de automação: `agent-browser --session xpag click @<ref>` funciona; `press Enter` no campo
também dispara o submit. Para ver a resposta sem adivinhar, patch de
`XMLHttpRequest.prototype.open/send` e ler `window.__x` (o app usa XHR, não `fetch`).

## Estado da tentativa (2026-11-23)

- Senha aceita; conta reconhecida ("Entrando como").
- `XPAG_RECOVERY_CODE` recusado como `Código inválido` (com e sem hífen) — código velho/já
  usado; formato `XXXXX-XXXXX` confere.
- `XPAG_PIN` (6 dígitos) **não** é 2FA (é PIN de operações: chave de API + saque); recusado.
- Nenhum segredo TOTP nas credenciais → **bloqueado** até a pessoa fornecer código de app ou
  recovery code novo. Não insistir (rate limit 429).

## Observado na API (mesmo dia, só leitura)

- `GET /balance` com as credenciais da conta → 200; moedas habilitadas: BRL, MXN, COP, CLP,
  USDT, USDC.
- `POST /cashin {}` (default BRL) → `403 maintenance` ("Recebimento via PIX em manutenção no
  momento"). **Pix BRL indisponível no momento da checagem.**
- ARS → `403 currency_disabled`; MXN mín 20,00; COP mín 10.000.
- Sandbox (`xpagsandbox_00000000`) → 200, mas só BRL/MXN/USDT/USDC.
