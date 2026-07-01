# test-bug-004-006-aula2-security.py
#
# Testes de caracterizacao/repro para BUG-004, BUG-005, BUG-006 (Aula 2 — seguranca).
#
# BUG-004: SQL injection via f-string em get_user().
#          main (buggy):    monta query com f-string — payload injetavel.
#          gabarito:        usa parametro vinculado — payload nao injetavel.
# BUG-005: eval() com input externo em run_command().
#          main (buggy):    chama eval(user_input).
#          gabarito:        allowlist de comandos, sem eval.
# BUG-006: pickle.loads() sem validacao em load_data().
#          main (buggy):    aceita 1 argumento (filepath).
#          gabarito:        exige 2 argumentos (filepath + expected_hmac).
#
# Comando de repro (versao buggy):
#   cd out/IH-261/repo-alunos
#   python -m pytest main/testes/test-bug-004-006-aula2-security.py -v
#
# Resultado esperado no main (buggy): FALHA
# Resultado esperado no gabarito:     PASSA
#
# Para testar o gabarito:
#   GABARITO=1 python -m pytest main/testes/test-bug-004-006-aula2-security.py -v

import os
import sys
import inspect
import ast
import importlib.util
import pytest


def _load_module(path):
    spec = importlib.util.spec_from_file_location("vulnerable_app", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_BASE         = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_GABARITO_PATH = os.path.join(_BASE, "gabaritos", "exercicios", "aula-2", "vulnerable_app.py")
_MAIN_PATH     = os.path.join(_BASE, "main", "exercicios", "aula-2", "vulnerable_app.py")
_USE_GABARITO  = os.environ.get("GABARITO", "0") == "1"
_TARGET_PATH   = _GABARITO_PATH if _USE_GABARITO else _MAIN_PATH


def _get_source():
    with open(_TARGET_PATH, encoding="utf-8") as f:
        return f.read()


# ── BUG-004: SQL injection via f-string ───────────────────────────────────────

class TestBug004SqlInjection:
    """
    BUG-004 — get_user() nao deve montar queries via f-string com input externo.

    FALHA no main (buggy): source contem f-string com username interpolado.
    PASSA no gabarito:     usa parametro vinculado cursor.execute(..., (username,)).
    """

    def test_no_fstring_query_in_get_user(self):
        """Query em get_user nao deve usar f-string com input externo."""
        source = _get_source()
        tree = ast.parse(source)

        # Percorre a funcao get_user e procura JoinedStr (f-string) em chamadas execute
        fstring_in_execute = False
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == "get_user":
                for child in ast.walk(node):
                    if isinstance(child, ast.Call):
                        func = child.func
                        # detecta cursor.execute(...)
                        if isinstance(func, ast.Attribute) and func.attr == "execute":
                            for arg in child.args:
                                if isinstance(arg, ast.JoinedStr):
                                    fstring_in_execute = True

        assert not fstring_in_execute, (
            "BUG-004: get_user() monta query SQL via f-string com input externo — "
            "SQL injection possivel. Use cursor.execute('... WHERE username = ?', (username,))"
        )

    def test_get_user_uses_parameterized_query(self):
        """get_user deve passar (username,) como segundo argumento para execute."""
        source = _get_source()
        tree = ast.parse(source)

        parameterized = False
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == "get_user":
                for child in ast.walk(node):
                    if isinstance(child, ast.Call):
                        func = child.func
                        if isinstance(func, ast.Attribute) and func.attr == "execute":
                            if len(child.args) >= 2:
                                parameterized = True

        assert parameterized, (
            "BUG-004: get_user() nao usa query parametrizada — "
            "adicione (username,) como segundo argumento de cursor.execute()"
        )


# ── BUG-005: eval() com input externo ─────────────────────────────────────────

class TestBug005EvalExec:
    """
    BUG-005 — run_command() nao deve chamar eval() com input externo.

    FALHA no main (buggy): source contem chamada eval(user_input).
    PASSA no gabarito:     allowlist de comandos, sem eval.
    """

    def test_no_eval_call_in_run_command(self):
        """run_command nao deve chamar eval() ou exec()."""
        source = _get_source()
        tree = ast.parse(source)

        eval_calls = []
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == "run_command":
                for child in ast.walk(node):
                    if isinstance(child, ast.Call):
                        func = child.func
                        if isinstance(func, ast.Name) and func.id in ("eval", "exec"):
                            eval_calls.append(func.id)

        assert len(eval_calls) == 0, (
            f"BUG-005: run_command() chama {eval_calls} com input externo — "
            "execucao arbitraria de codigo. Use allowlist de comandos."
        )

    def test_run_command_has_allowlist(self):
        """O modulo deve definir uma allowlist de comandos permitidos."""
        mod = _load_module(_TARGET_PATH)
        assert hasattr(mod, "_ALLOWED_COMMANDS"), (
            "BUG-005: _ALLOWED_COMMANDS nao encontrado — "
            "run_command aceita qualquer input sem validacao"
        )

    def test_run_command_rejects_arbitrary_code(self):
        """run_command deve rejeitar input fora da allowlist com ValueError."""
        mod = _load_module(_TARGET_PATH)
        with pytest.raises((ValueError, Exception)):
            # payload tipico de exploracao via eval
            mod.run_command("__import__('os').getcwd()")


# ── BUG-006: pickle.loads sem validacao ───────────────────────────────────────

class TestBug006PickleWithoutValidation:
    """
    BUG-006 — load_data() nao deve chamar pickle.loads() sem validar a origem dos dados.

    FALHA no main (buggy): load_data aceita apenas filepath e desserializa sem verificacao.
    PASSA no gabarito:     load_data exige expected_hmac e valida assinatura antes de desserializar.
    """

    def test_load_data_requires_hmac_parameter(self):
        """load_data deve exigir parametro de validacao (expected_hmac) alem do filepath."""
        mod = _load_module(_TARGET_PATH)
        func = getattr(mod, "load_data", None)
        assert func is not None, "load_data nao encontrada"
        sig = inspect.signature(func)
        params = list(sig.parameters.keys())
        assert len(params) >= 2, (
            f"BUG-006: load_data aceita apenas {params} — "
            "nao ha validacao de origem antes de pickle.loads(). "
            "Adicione expected_hmac como segundo parametro."
        )

    def test_load_data_second_param_is_hmac(self):
        """Segundo parametro de load_data deve indicar validacao (nome contem 'hmac' ou 'signature')."""
        mod = _load_module(_TARGET_PATH)
        sig = inspect.signature(mod.load_data)
        params = list(sig.parameters.keys())
        if len(params) < 2:
            pytest.fail("BUG-006: load_data tem menos de 2 parametros")
        second_param = params[1].lower()
        assert any(kw in second_param for kw in ("hmac", "sig", "hash", "mac")), (
            f"BUG-006: segundo parametro '{params[1]}' nao indica validacao criptografica. "
            "Esperado: expected_hmac ou similar."
        )
