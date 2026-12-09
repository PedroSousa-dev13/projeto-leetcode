#!/usr/bin/env python3
"""Confere as solucoes de referencia Java e C++ dos modulos de Estruturas de Dados.

O `build-dsa-levels.py` so executa a referencia **python** (e dela que deriva a
expectativa dos casos). As referencias java e cpp nunca sao executadas na
geracao, e nesta maquina o `java`/`g++` nem estao no PATH -- por isso ficam aqui
os caminhos conhecidos.

Este script compila cada referencia uma vez por problema e corre-a contra as
mesmas entradas, comparando com a saida da referencia python (que ja foi
validada). Sem toolchain, salta a linguagem em vez de falhar.

Uso:
    python tools/check-dsa-refs.py
    python tools/check-dsa-refs.py --only stacks --lang java
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from dsa_stacks import MODULE as STACKS          # noqa: E402
from dsa_queues import MODULE as QUEUES          # noqa: E402
from dsa_trees import MODULE as TREES            # noqa: E402
from dsa_graphs import MODULE as GRAPHS          # noqa: E402
from dsa_heaps import MODULE as HEAPS            # noqa: E402
from dsa_traversal import MODULE as TRAVERSAL    # noqa: E402
from dsa_dp import MODULE as DP                  # noqa: E402

MODULES = [STACKS, QUEUES, TREES, GRAPHS, HEAPS, TRAVERSAL, DP]

JAVA_HOME = Path(r"C:\Program Files\Eclipse Adoptium\jdk-21.0.13.10002-hotspot\bin")
JAVA = JAVA_HOME / "java.exe"
JAVAC = JAVA_HOME / "javac.exe"
GPP = Path(r"C:\MinGW\bin\g++.exe")
MINGW_BIN = Path(r"C:\MinGW\bin")


def run_python(code: str, stdin: str) -> str:
    proc = subprocess.run([sys.executable, "-c", code], input=stdin,
                          capture_output=True, text=True, timeout=20)
    if proc.returncode != 0:
        raise SystemExit(f"referencia python falhou: {proc.stderr.strip()[:200]}")
    return proc.stdout


def tool_env(extra: Path) -> dict[str, str]:
    """PATH tem de incluir a pasta da ferramenta: o g++ 6.3 so encontra o
    `cc1plus` (e o `libstdc++-6.dll` em execucao) se o bin dele la estiver."""
    env = dict(os.environ)
    env["PATH"] = str(extra) + os.pathsep + env.get("PATH", "")
    return env


def build_java(code: str, work: Path) -> list[str]:
    src = work / "Main.java"
    src.write_text(code, encoding="utf-8")
    env = tool_env(JAVA_HOME)
    proc = subprocess.run([str(JAVAC), "-encoding", "UTF-8", "-d", str(work), str(src)],
                          capture_output=True, text=True, timeout=120, env=env)
    if proc.returncode != 0:
        raise RuntimeError(f"javac: {proc.stderr.strip()[:300]}")
    return [str(JAVA), "-cp", str(work), "Main"]


def build_cpp(code: str, work: Path) -> list[str]:
    src = work / "main.cpp"
    exe = work / "main.exe"
    src.write_text(code, encoding="utf-8")
    env = tool_env(MINGW_BIN)
    proc = subprocess.run([str(GPP), "-O1", "-std=c++14", "-o", str(exe), str(src)],
                          capture_output=True, text=True, timeout=180, env=env)
    if proc.returncode != 0:
        raise RuntimeError(f"g++: {proc.stderr.strip()[:300]}")
    return [str(exe)]


def compare(label: str, cmd: list[str], inputs: list[str], expected: list[str],
            env: dict[str, str]) -> list[str]:
    issues = []
    for stdin, want in zip(inputs, expected):
        proc = subprocess.run(cmd, input=stdin, capture_output=True, text=True,
                              timeout=30, env=env)
        if proc.returncode != 0:
            issues.append(f"{label}: crash (exit {proc.returncode}) em {stdin.strip()!r}"
                          f" :: {proc.stderr.strip()[:160]}")
            continue
        got = proc.stdout
        if got.strip() != want.strip():
            issues.append(f"{label}: saida diferente em {stdin.strip()!r}"
                          f" :: esperado {want.strip()!r}, obtido {got.strip()!r}")
    return issues


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    ap.add_argument("--lang", choices=["java", "cpp"])
    args = ap.parse_args()

    langs = [args.lang] if args.lang else ["java", "cpp"]
    tools = {}
    if "java" in langs:
        if JAVAC.exists():
            tools["java"] = build_java
        else:
            print(f"SKIP  java: javac nao encontrado em {JAVAC}")
    if "cpp" in langs:
        if GPP.exists():
            tools["cpp"] = build_cpp
        else:
            print(f"SKIP  cpp: g++ nao encontrado em {GPP}")

    if not tools:
        raise SystemExit("nenhum toolchain disponivel; nada a fazer")

    selected = [m for m in MODULES if not args.only or m["key"] == args.only]
    if not selected:
        raise SystemExit(f"modulo desconhecido: {args.only}")

    issues: list[str] = []
    checked = 0
    for module in selected:
        for spec in module["problems"]:
            expected = [run_python(spec["reference"]["python"], s) for s in spec["inputs"]]
            for lang, builder in tools.items():
                label = f"{module['key']}/{spec['title']}[{lang}]"
                with tempfile.TemporaryDirectory() as tmp:
                    try:
                        cmd = builder(spec["reference"][lang], Path(tmp))
                    except RuntimeError as exc:
                        issues.append(f"{label}: {exc}")
                        continue
                    found = compare(label, cmd, spec["inputs"], expected,
                                    tool_env(JAVA_HOME if lang == "java" else MINGW_BIN))
                    issues.extend(found)
                    checked += 1
                    print(f"{'FALHA' if found else 'OK   '} {label}")

    print(f"\n{checked} referencia(s) verificada(s), {len(issues)} problema(s)")
    for issue in issues:
        print(f"  ERRO {issue}")
    raise SystemExit(1 if issues else 0)


if __name__ == "__main__":
    main()
