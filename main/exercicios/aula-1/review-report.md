# Review Report — `sample_code.py`

**Alvo:** `exercicios/aula-1/sample_code.py`
**Data:** 2026-07-01
**Método:** fan-out `/review` — 3 subagents em paralelo (`code-reviewer`, `smell-detector`, `maint-reviewer`), consolidado por local/tema (severidade = maior entre os agentes).
**Fase:** detecção apenas — o código-alvo **não** foi modificado. A correção é um passo humano posterior.

## Resumo

| Severidade | Qtd |
|------------|-----|
| critical   | 1   |
| high       | 5   |
| medium     | 9   |
| low        | 1   |
| **Total**  | **16** |

| # | Severidade | Achado | Local | Reportado por |
|---|-----------|--------|-------|---------------|
| 1 | critical | KeyError em `order["order_id"]` sem validação | `sample_code.py:64` | code-reviewer |
| 2 | high | Branch morto `if False:` | `sample_code.py:35-36` | code-reviewer, smell-detector, maint-reviewer |
| 3 | high | TODO `employee` comentado — caso silenciosamente ignorado | `sample_code.py:19-20` | smell-detector, maint-reviewer |
| 4 | high | KeyError em `item["price"]` / `item["qty"]` | `sample_code.py:59` | code-reviewer |
| 5 | high | Duplicação de ramos idênticos em `generate_report` | `sample_code.py:71-82` | smell-detector, maint-reviewer |
| 6 | high | Validação inline acoplada em `process_order` | `sample_code.py:50-55` | maint-reviewer |
| 7 | medium | AttributeError em `generate_report` quando `data` é `None` | `sample_code.py:70` | code-reviewer |
| 8 | medium | TypeError com `coupon_value` não numérico | `sample_code.py:32` | code-reviewer |
| 9 | medium | Lista longa de parâmetros (7 posicionais) | `sample_code.py:7` | smell-detector, maint-reviewer |
| 10 | medium | Números mágicos nas taxas de desconto | `sample_code.py:12,14,24,26` | smell-detector |
| 11 | medium | Anti-pattern de comparação `== True` | `sample_code.py:22,30` | code-reviewer, smell-detector, maint-reviewer |
| 12 | medium | `elif` no-op que soma `0.0` | `sample_code.py:16-18,27-28` | smell-detector, maint-reviewer |
| 13 | medium | Duplicação de retornos de erro em `process_order` | `sample_code.py:51-55` | smell-detector |
| 14 | medium | Despacho por `user_type` sem tabela/estratégia | `sample_code.py:11-18` | maint-reviewer |
| 15 | medium | Aninhamento triplo na validação de cupom | `sample_code.py:30-33` | maint-reviewer |
| 16 | low | Código morto — `debug_log` comentado | `sample_code.py:39` | smell-detector |

---

## 🔴 Critical

### 1. KeyError em `order["order_id"]` sem validação prévia
- **Local:** `sample_code.py:64`
- **Reportado por:** code-reviewer
- **Descrição:** A função valida `items` e `customer_id` (linhas 52-55), mas o retorno de sucesso acessa `order["order_id"]` sem checar se a chave existe. Um pedido válido em tudo o mais, porém sem `order_id`, gera `KeyError` em vez do `{"status": "error"}` prometido pelo contrato de retorno da função.
- **Sugestão:** Incluir `order_id` no bloco de guards: `if "order_id" not in order or order["order_id"] is None: return {"status": "error", "message": "pedido invalido"}`.

---

## 🟠 High

### 2. Branch morto `if False:`
- **Local:** `sample_code.py:35-36`
- **Reportado por:** code-reviewer, smell-detector, maint-reviewer
- **Descrição:** `if False:` é inatingível — `discount = price` nunca executa. Além de código morto, mascara a intenção: sugere uma regra de "nivelar desconto ao preço" que na verdade já é coberta pelo cap nas linhas 41-42. Leitores podem assumir que há lógica ativa ali.
- **Sugestão:** Remover o bloco. A regra de cap já existe (linhas 41-42); se houver uma condição real que deveria disparar o reset, torná-la explícita.

### 3. TODO `employee` comentado — caso silenciosamente ignorado
- **Local:** `sample_code.py:19-20`
- **Reportado por:** smell-detector, maint-reviewer
- **Descrição:** O ramo `employee` está comentado com "TODO: implementar depois". Se `"employee"` for passado como `user_type`, nenhum ramo casa e o desconto fica em `0.0` sem aviso — comportamento silenciosamente errado, não apenas código morto.
- **Sugestão:** Implementar o caso agora ou lançar `NotImplementedError` explicitamente para tipos não suportados; remover o comentário e rastrear a feature em um ticket.

### 4. KeyError em `item["price"]` / `item["qty"]`
- **Local:** `sample_code.py:59`
- **Reportado por:** code-reviewer
- **Descrição:** O loop assume que todo item possui `price` e `qty`. Um item sem qualquer dessas chaves levanta `KeyError`, crashando em vez de retornar o objeto de erro padronizado — caminho realista em integração com sistemas externos.
- **Sugestão:** Validar cada item antes do acesso: `if "price" not in item or "qty" not in item: return {"status": "error", "message": "item invalido"}`.

### 5. Duplicação de ramos idênticos em `generate_report`
- **Local:** `sample_code.py:71-82`
- **Reportado por:** smell-detector, maint-reviewer
- **Descrição:** Os ramos `int`, `str` e `else` executam corpo idêntico (`f"{key}: {value}"` + `append`). A única diferença real é a formatação do `float`. Qualquer mudança no formato padrão precisa ser replicada em três lugares — garantia de dessincronização.
- **Sugestão:** Colapsar em dois ramos: `line = f"{key}: {value:.2f}" if isinstance(value, float) else f"{key}: {value}"` e um único `lines.append(line)`.

### 6. Validação inline acoplada em `process_order`
- **Local:** `sample_code.py:50-55`
- **Reportado por:** maint-reviewer
- **Descrição:** As guardas de validação estão embutidas na função de orquestração, acoplando validação e processamento. Para testar apenas a validação é preciso passar pela função inteira; reusar em outro ponto de entrada exigiria duplicação. (O próprio comentário na linha 49 já sinaliza o problema.)
- **Sugestão:** Extrair `validate_order(order) -> tuple[bool, str]` (ou exceção de domínio). `process_order` passa a: `valid, msg = validate_order(order); if not valid: return {"status": "error", "message": msg}`.

---

## 🟡 Medium

### 7. AttributeError em `generate_report` quando `data` é `None`
- **Local:** `sample_code.py:70`
- **Reportado por:** code-reviewer
- **Descrição:** `data.items()` é chamado sem checar se `data` é `dict`. Chamada com `None` ou objeto sem `.items()` levanta `AttributeError`. A docstring não documenta restrição de tipo.
- **Sugestão:** Guard no início: `if not isinstance(data, dict): return ""` (ou `raise TypeError` com mensagem clara).

### 8. TypeError com `coupon_value` não numérico
- **Local:** `sample_code.py:32`
- **Reportado por:** code-reviewer
- **Descrição:** A validação checa apenas `is not None` e `> 0`. Se `coupon_value` for string (ex.: `"10"`), `> 0` levanta `TypeError` em vez de ignorar o cupom inválido.
- **Sugestão:** `isinstance(coupon_value, (int, float)) and coupon_value > 0`.

### 9. Lista longa de parâmetros (7 posicionais)
- **Local:** `sample_code.py:7`
- **Reportado por:** smell-detector, maint-reviewer
- **Descrição:** Sete parâmetros posicionais elevam o risco de troca silenciosa (ex.: `has_coupon`/`coupon_value` são bool/float e podem inverter sem erro de tipo). A função acumula três responsabilidades: desconto por tipo, por fidelidade e por cupom.
- **Sugestão:** Agrupar em objetos coesos (`dataclass`/`TypedDict`), ex.: `CouponInfo(code, value)` e `UserContext(user_type, is_member, years_of_membership)`; ou dividir em funções menores compostas.

### 10. Números mágicos nas taxas de desconto
- **Local:** `sample_code.py:12,14,24,26`
- **Reportado por:** smell-detector
- **Descrição:** Taxas `0.20`, `0.10`, `0.05`, `0.02` hardcoded, sem nome. Mudar a política exige grep; `0.10` não comunica "desconto premium".
- **Sugestão:** Constantes nomeadas no topo do módulo: `DISCOUNT_VIP = 0.20`, `DISCOUNT_PREMIUM = 0.10`, `DISCOUNT_LOYALTY_5Y = 0.05`, `DISCOUNT_LOYALTY_1Y = 0.02`.

### 11. Anti-pattern de comparação `== True`
- **Local:** `sample_code.py:22,30`
- **Reportado por:** code-reviewer, smell-detector, maint-reviewer
- **Descrição:** `is_member == True` e `has_coupon == True` são redundantes e falham para truthy não-booleanos (`1`, `"yes"`), silenciosamente ignorando o desconto/cupom nesses casos.
- **Sugestão:** `if is_member:` e `if has_coupon:`.

### 12. `elif` no-op que soma `0.0`
- **Local:** `sample_code.py:16-18,27-28`
- **Reportado por:** smell-detector, maint-reviewer
- **Descrição:** Ramos `regular`, `guest` e `years_of_membership >= 0` somam `0.0` — não alteram estado. Inflam a leitura com intenção falsa e convidam a bugs futuros se alguém adicionar lógica presumindo uma regra ali.
- **Sugestão:** Remover os ramos no-op; a ausência de ramo é a documentação correta de "sem desconto".

### 13. Duplicação de retornos de erro em `process_order`
- **Local:** `sample_code.py:51-55`
- **Reportado por:** smell-detector
- **Descrição:** Três `return {"status": "error", "message": "pedido invalido"}` idênticos. Mudança de chave/mensagem (i18n, código de erro) exige atualizar três pontos.
- **Sugestão:** Extrair helper `_invalid_order()` ou consolidar as validações num bloco único com `or`.

### 14. Despacho por `user_type` sem tabela/estratégia
- **Local:** `sample_code.py:11-18`
- **Reportado por:** maint-reviewer
- **Descrição:** Cadeia `if/elif` mistura lógica de negócio (qual desconto) com despacho (como escolher). Novos tipos exigem editar a função e acertar a ordem dos `elif`.
- **Sugestão:** Tabela: `USER_DISCOUNTS = {"vip": 0.20, "premium": 0.10, "regular": 0.0, "guest": 0.0}` → `discount += price * USER_DISCOUNTS.get(user_type, 0.0)`.

### 15. Aninhamento triplo na validação de cupom
- **Local:** `sample_code.py:30-33`
- **Reportado por:** maint-reviewer
- **Descrição:** Três `if` aninhados para o que é logicamente a conjunção de três predicados; cada regra nova (expiração, unicidade) adiciona mais um nível.
- **Sugestão:** Achatar: `if has_coupon and coupon_code and isinstance(coupon_value, (int, float)) and coupon_value > 0: discount += coupon_value` (ou extrair `_apply_coupon(...)`). Cobre também o achado #8.

---

## 🟢 Low

### 16. Código morto — `debug_log` comentado
- **Local:** `sample_code.py:39`
- **Reportado por:** smell-detector
- **Descrição:** `# debug_log = f"discount={result}"` é resquício de debug. Não agrega documentação nem comportamento.
- **Sugestão:** Remover a linha.

---

## Gate de HITL

- **`low` / `medium` (10 achados):** registrados automaticamente neste relatório — seguem para correção pelo fluxo normal.
- **⚠️ `high` / `critical` (6 achados) — requerem revisão humana ANTES de prosseguir:**
  - #1 (critical) — KeyError `order["order_id"]` — `sample_code.py:64`
  - #2 (high) — Branch morto `if False:` — `sample_code.py:35-36`
  - #3 (high) — TODO `employee` silenciosamente ignorado — `sample_code.py:19-20`
  - #4 (high) — KeyError `item["price"]`/`item["qty"]` — `sample_code.py:59`
  - #5 (high) — Duplicação em `generate_report` — `sample_code.py:71-82`
  - #6 (high) — Validação acoplada em `process_order` — `sample_code.py:50-55`

**Nenhuma correção foi aplicada.** Aprovação humana dos achados `high`/`critical` é obrigatória antes de qualquer alteração no código-alvo.
