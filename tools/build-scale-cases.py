#!/usr/bin/env python3
"""Acrescenta casos-limite visiveis e um caso de escala oculto a cada tarefa.

Regras (ver "CodeQuest - Implementar - Maxima Prioridade", itens 4 e 7):

* Casos-limite VISIVEIS: a saida esperada e calculada pela solucao de referencia
  da propria tarefa (nunca inventada). O `--verify` confirma depois que as cinco
  linguagens concordam com o valor guardado.
* Caso de ESCALA (n >= 1000): entra como `hidden: true` e SEM `expectedOutput`.
  A expectativa e derivada em execucao pela referencia, por isso o JSON nao incha
  nem revela a resposta.

Como a expectativa e calculada — cada linguagem corre a sua propria referencia:
* Python -> `python`; PHP -> `php` (com validacao extra: a saida tem de bater
  certo sem supressao de erros, senao um warning ia para o stdout e nem a
  referencia passaria); Rust -> `rustc`; Java -> `javac`+`java`; C++ -> `g++`;
  C# -> `dotnet build` de um projecto temporario.

* Excepcoes, por desenho e nao por esquecimento:
* Tarefas sem entrada (saida fixa) ficam com 1 caso: nao ha fronteira a variar.
* Nivel 9 (recursao) nao leva caso de escala: n=1000 rebenta o limite de recursao
  e valores negativos entram em recursao infinita. Leva casos-limite visiveis
  como qualquer outra tarefa — a expectativa e derivada correndo a referencia, e
  uma variante que rebente (recursao infinita, estouro de pilha) e descartada.

Uso:
    python tools/build-scale-cases.py --dry-run
    python tools/build-scale-cases.py
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content"
LANGS = ["python", "java", "csharp", "cpp", "rust", "php"]

TARGET_CASES = 6
SCALE_N = 1000

INT = re.compile(r"^-?\d+$")


# ---------------------------------------------------------------- referencias

def _run(cmd: list[str], stdin: str, cwd: str | None = None, extra_path: str | None = None) -> str | None:
    env = None
    if extra_path:
        import os
        env = dict(os.environ)
        env["PATH"] = extra_path + os.pathsep + env.get("PATH", "")
    try:
        proc = subprocess.run(cmd, input=stdin, capture_output=True, text=True,
                              timeout=20, cwd=cwd, env=env)
    except subprocess.TimeoutExpired:
        return None
    return proc.stdout if proc.returncode == 0 else None


def run_python(code: str, stdin: str) -> str | None:
    return _run([sys.executable, "-c", code], stdin)


def run_rust(code: str, stdin: str) -> str | None:
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "main.rs"
        exe = Path(tmp) / "main.exe"
        src.write_text(code, encoding="utf-8")
        build = subprocess.run(["rustc", "--edition", "2021", "-O", str(src), "-o", str(exe)],
                               capture_output=True, text=True)
        if build.returncode != 0:
            return None
        return _run([str(exe)], stdin, cwd=tmp)


def run_php(code: str, stdin: str) -> str | None:
    php = shutil.which("php") or shutil.which("php.exe")
    if php is None:
        # locais de instalacao usuais (XAMPP/Laragon), como o RuntimeDetector da app
        for root in (r"C:\laragon\bin\php", r"C:\xampp\php", r"C:\tools\php", r"C:\php"):
            base = Path(root)
            if base.is_dir():
                for cand in sorted(base.glob("**/php.exe")):
                    php = str(cand)
                    break
            if php:
                break
    if php is None:
        # winget: Packages\PHP.PHP.8.x_*\php.exe
        winget = Path.home() / "AppData" / "Local" / "Microsoft" / "WinGet" / "Packages"
        if winget.is_dir():
            for cand in sorted(winget.glob("PHP.PHP*/php.exe")):
                php = str(cand)
                break
    if php is None:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "main.php"
        path.write_text(code, encoding="utf-8")

        def _run(extra: list[str]) -> subprocess.CompletedProcess | None:
            try:
                return subprocess.run([php, *extra, str(path)],
                                      input=stdin.encode("utf-8"),
                                      capture_output=True, timeout=20)
            except subprocess.TimeoutExpired:
                return None  # recursao infinita ou lento demais: caso descartado

        # 1. expectativa limpa: erros do PHP fora do stdout
        quiet = _run(["-d", "display_errors=0", "-d", "error_reporting=0"])
        if quiet is None or quiet.returncode != 0:
            return None
        expected = quiet.stdout.decode("utf-8")
        # 2. validacao como o juiz corre (sem supressao): um warning do PHP
        # (Undefined array key nas fronteiras, por exemplo) ia para o stdout e
        # nenhum jogador passaria o caso — a expectativa limpa nao serve.
        loud = _run([])
        if loud is None or loud.returncode != 0:
            return None
        if loud.stdout.decode("utf-8") != expected:
            return None
    return expected


def run_java(code: str, stdin: str) -> str | None:
    javac = shutil.which("javac")
    java = shutil.which("java")
    if javac is None or java is None:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "Main.java"
        src.write_text(code, encoding="utf-8")
        build = subprocess.run([javac, str(src)], capture_output=True, timeout=60, cwd=tmp)
        if build.returncode != 0:
            return None
        return _run([java, "-cp", tmp, "Main"], stdin, cwd=tmp)


def run_csharp(code: str, stdin: str) -> str | None:
    dotnet = shutil.which("dotnet")
    if dotnet is None:
        return None
    # ignore_cleanup_errors: o node de MSBuild (node reuse) pode demorar a largar
    # o lock do bin\ — sem isto, o cleanup do TemporaryDirectory rebenta com
    # PermissionError e mata a ferramenta inteira. MSBUILDDISABLENODEREUSE=1
    # evita que o node fique vivo de todo.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        (Path(tmp) / "Program.cs").write_text(code, encoding="utf-8")
        (Path(tmp) / "App.csproj").write_text(
            '<Project Sdk="Microsoft.NET.Sdk">\n'
            '  <PropertyGroup>\n'
            '    <OutputType>Exe</OutputType>\n'
            '    <TargetFramework>net8.0</TargetFramework>\n'
            '    <ImplicitUsings>enable</ImplicitUsings>\n'
            '    <AssemblyName>App</AssemblyName>\n'
            '  </PropertyGroup>\n'
            '</Project>\n', encoding="utf-8")
        build = subprocess.run(
            [dotnet, "build", "App.csproj", "-c", "Debug", "--nologo", "-v", "q"],
            capture_output=True, timeout=120, cwd=tmp,
            env={**os.environ, "MSBUILDDISABLENODEREUSE": "1"})
        if build.returncode != 0:
            return None
        dll = str(Path(tmp) / "bin" / "Debug" / "net8.0" / "App.dll")
        return _run([dotnet, "exec", dll], stdin, cwd=tmp)


def run_cpp(code: str, stdin: str) -> str | None:
    gpp = shutil.which("g++") or shutil.which("g++.exe")
    if gpp is None:
        return None
    # o exe do MinGW precisa das DLLs que vivem ao lado do compilador
    env_path = str(Path(gpp).parent)
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "main.cpp"
        src.write_text(code, encoding="utf-8")
        exe = str(Path(tmp) / "main.exe")
        build = subprocess.run([gpp, str(src), "-o", exe], capture_output=True, timeout=120, cwd=tmp)
        if build.returncode != 0:
            return None
        return _run([exe], stdin, cwd=tmp, extra_path=env_path)


DERIVE = {
    "python": run_python,
    "rust": run_rust,
    "php": run_php,
    "java": run_java,
    "csharp": run_csharp,
    "cpp": run_cpp,
}


# --------------------------------------------------------------------- formas

def classify(problem: dict) -> tuple[str, int]:
    """Devolve (forma, aridade) a partir dos casos existentes."""
    inputs = [c["input"] for c in problem["testCases"]]
    if all(i.strip() == "" for i in inputs):
        return "none", 0

    lines = [i.strip().split("\n") for i in inputs]

    if all(len(l) >= 2 and INT.match(l[0].strip()) for l in lines):
        counts = [(int(l[0]), len(l) - 1) for l in lines]
        if counts and all(n == rest for n, rest in counts):
            return "n_then_lines", 0

    if all(len(l) == 2 for l in lines) and all(
        all(INT.match(t) for t in l[1].split()) for l in lines
    ):
        return "ints_plus_int", 0

    if all(len(l) == 1 and all(INT.match(t) for t in l[0].split()) for l in lines):
        sizes = {len(l[0].split()) for l in lines}
        return ("ints_fixed", sizes.pop()) if len(sizes) == 1 else ("ints_var", 0)

    if all(len(l) == 1 for l in lines):
        return "words", 0

    return "other", 0


def edge_inputs(shape: str, arity: int) -> list[str]:
    if shape == "none":
        return []
    # "ints_plus_int" so identifica duas linhas de inteiros; nao sabe quantos
    # numeros a primeira linha anuncia nem quantos vem depois. Gerar "5\n5\n"
    # produz entradas malformadas cuja expectativa so "passa" por comportamento
    # indefinido no compilador local (o CI, com outro compilador, discorda).
    # Estas tarefas ficam sem casos-limite gerados, por decisao.
    if shape == "ints_plus_int":
        return []
    if shape == "ints_fixed":
        if arity == 1:
            return ["0\n", "1\n", "-1\n", "2\n", "3\n", "7\n", "100\n"]
        return [" ".join(["0"] * arity) + "\n",
                " ".join(["-1"] * arity) + "\n",
                " ".join(["1000"] * arity) + "\n"]
    if shape == "ints_var":
        return ["5\n", "-1 0 1\n"]
    if shape == "ints_plus_int":
        return ["5\n5\n", "1\n1\n", "0\n0\n", "1000\n1000\n"]
    if shape == "words":
        return ["z\n", "ab\n", "A\n"]
    if shape == "n_then_lines":
        return ["1\nA 10\n", "2\nA 5\nB 9\n"]
    return []


def scale_input(shape: str, arity: int) -> str | None:
    if shape == "ints_fixed" and arity == 1:
        return f"{SCALE_N}\n"
    if shape == "ints_var":
        return " ".join(str(i) for i in range(1, SCALE_N + 1)) + "\n"
    if shape == "ints_plus_int":
        return " ".join(str(i) for i in range(1, SCALE_N + 1)) + f"\n{SCALE_N}\n"
    if shape == "words":
        return " ".join(f"w{i}" for i in range(1, SCALE_N + 1)) + "\n"
    if shape == "n_then_lines":
        rows = "\n".join(f"N{i} {i}" for i in range(1, SCALE_N + 1))
        return f"{SCALE_N}\n{rows}\n"
    if shape == "ints_fixed" and arity in (2, 3):
        return " ".join([str(SCALE_N)] * arity) + "\n"
    return None


def level_of(problem: dict) -> int:
    match = re.search(r"-(\d+)-", problem["id"])
    return int(match.group(1)) if match else 0


# ---------------------------------------------------------------------- build

def is_n_then_lines(input_text: str) -> bool:
    lines = input_text.strip().split("\n")
    if len(lines) < 2 or not INT.match(lines[0].strip()):
        return False
    return int(lines[0]) == len(lines) - 1


def mutated_variants(input_text: str) -> list[str]:
    """Variantes que preservam a estrutura de linhas do caso original.

    Serve as linguagens cujo currículo nao e homonimo do Python (Rust): em vez de
    inventar uma forma nova, trocam-se os numeros (ou as palavras) por fronteiras
    mantendo as linhas, para que o mesmo programa continue a ler o que espera.
    """
    lines = input_text.strip().split("\n")
    has_int = any(INT.match(t) for line in lines for t in line.split())
    out: list[str] = []

    if has_int:
        for value in ("0", "1", "-1", "1000", "-1000"):
            mutated = []
            for line in lines:
                tokens = line.split()
                mutated.append(" ".join(value if INT.match(t) else t for t in tokens) if tokens else line)
            candidate = "\n".join(mutated) + "\n"
            if candidate != input_text:
                out.append(candidate)
    else:
        for value in ("z", "ab", "A", "xyz"):
            mutated = []
            for line in lines:
                tokens = line.split()
                mutated.append(" ".join(value for _ in tokens) if tokens else line)
            candidate = "\n".join(mutated) + "\n"
            if candidate != input_text:
                out.append(candidate)

    return out


def planned_edges(problem: dict, log: list[str]) -> list[tuple[str, str]]:
    """Todos os casos-limite validos (sem limite de quantidade), com expectativa derivada."""
    # Problema ja satisfeito (6+ casos e caso oculto): nao gasta compilacoes.
    if len(problem["testCases"]) >= TARGET_CASES and any(c.get("hidden") for c in problem["testCases"]):
        return []

    shape, arity = classify(problem)
    existing = {c["input"] for c in problem["testCases"]}
    out: list[tuple[str, str]] = []

    if shape == "none":
        return out

    derive = DERIVE.get(problem.get("_lang", ""))
    if derive is None:
        return out

    if shape == "other":
        candidates = mutated_variants(problem["testCases"][0]["input"])
    else:
        candidates = edge_inputs(shape, arity)

    for candidate in candidates:
        if candidate in existing:
            continue
        expected = derive(problem["referenceSolution"], candidate)
        if expected is None:
            log.append(f"SKIP  {problem['id']}: referencia falhou em {candidate!r}")
            continue
        out.append((candidate, expected))

    return out


def apply(problem: dict, edges: list[tuple[str, str]], log: list[str]) -> bool:
    shape, arity = classify(problem)
    existing = {c["input"] for c in problem["testCases"]}
    changed = False

    for candidate, expected in edges:
        if len(problem["testCases"]) >= TARGET_CASES:
            break
        if candidate in existing:
            continue
        problem["testCases"].append({"input": candidate, "expectedOutput": expected})
        existing.add(candidate)
        changed = True

    if level_of(problem) != 9 and not any(c.get("hidden") for c in problem["testCases"]):
        candidate = scale_input(shape, arity)
        if candidate and candidate not in existing:
            problem["testCases"].append({"input": candidate, "hidden": True})
            changed = True

    if len(problem["testCases"]) < TARGET_CASES:
        log.append(f"THIN  {problem['id']}: {len(problem['testCases'])} casos ({shape})")

    return changed


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    log: list[str] = []
    data = {lang: json.loads((CONTENT / "levels" / f"{lang}.json").read_text(encoding="utf-8"))
            for lang in LANGS}

    # 1. Cada linguagem deriva a sua propria expectativa, correndo a sua propria
    # referencia. Ja houve uma versao que emprestava as expectativas do Python
    # as tarefas homonimas de Java/C#/C++: as fronteiras novas mostraram que os
    # homonimos nem sempre leem a mesma forma de entrada, e o judge chumbava a
    # referencia com NoSuchElementException. Derivar local e a unica forma de o
    # caso ser sempre passavel pela propria referencia.
    edges_by_id: dict[str, list[tuple[str, str]]] = {}

    for lang in LANGS:
        for level in data[lang]["levels"]:
            for problem in level["problems"]:
                problem["_lang"] = lang
                edges_by_id[problem["id"]] = planned_edges(problem, log)

    # 3. Aplicar.
    for lang in LANGS:
        changed = 0
        for level in data[lang]["levels"]:
            for problem in level["problems"]:
                if apply(problem, edges_by_id.get(problem["id"], []), log):
                    changed += 1
                problem.pop("_lang", None)
        log.append(f"== {lang}: {changed} tarefas alteradas")

        if not args.dry_run:
            path = CONTENT / "levels" / f"{lang}.json"
            path.write_text(json.dumps(data[lang], ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8")

    print("\n".join(log))
    print(f"\n{'PLANO' if args.dry_run else 'APLICADO'}")


if __name__ == "__main__":
    main()
