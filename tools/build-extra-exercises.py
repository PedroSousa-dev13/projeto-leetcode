#!/usr/bin/env python3
"""Acrescenta exercicios ao catalogo de frameworks:
- 2 problemas novos a cada um dos 5 tracks existentes
- 5 problemas SQL para o PostgreSQL (runner SQLite)
- 6 problemas SQL novos contra o dataset sintetico (schema.sql alargado)
- 2 problemas para cada um dos 5 frameworks novos

As saidas esperadas voltam a ser calculadas correndo as solucoes de referencia.
O dataset dos exercicios SQL vive em CodeQuest/Content/sql/schema.sql e e
regenerado por tools/build-sql-dataset.py - corre esse primeiro.
Importa os runners de build-framework-exercises.py para nao os duplicar.
"""

from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

# o ficheiro original tem hifens no nome: carregar por caminho, nao por import
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "build_framework_exercises", HERE / "build-framework-exercises.py")
_build = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_build)
run_csharp, run_java, run_python, run_rust, run_php = (
    _build.run_csharp, _build.run_java, _build.run_python, _build.run_rust, _build.run_php)

OUT = ROOT / "CodeQuest" / "Content" / "framework-exercises.json"
SCHEMA = ROOT / "CodeQuest" / "Content" / "sql" / "schema.sql"

RUNNERS = {
    "python": run_python,
    "java": run_java,
    "csharp": run_csharp,
    "rust": run_rust,
    "php": run_php,
}

FWEX = HERE / "framework_exercises"
LARAVEL_1 = (FWEX / "fw-laravel-1.php").read_text(encoding="utf-8")
LARAVEL_2 = (FWEX / "fw-laravel-2.php").read_text(encoding="utf-8")
LARAVEL_3 = (FWEX / "fw-laravel-3.php").read_text(encoding="utf-8")
LARAVEL_4 = (FWEX / "fw-laravel-4.php").read_text(encoding="utf-8")
SYMFONY_1 = (FWEX / "fw-symfony-1.php").read_text(encoding="utf-8")
SYMFONY_2 = (FWEX / "fw-symfony-2.php").read_text(encoding="utf-8")
SYMFONY_3 = (FWEX / "fw-symfony-3.php").read_text(encoding="utf-8")
SYMFONY_4 = (FWEX / "fw-symfony-4.php").read_text(encoding="utf-8")


def problem(pid, title, description, starter, xp, hints, reference, inputs):
    return {
        "id": pid,
        "title": title,
        "description": description,
        "starterCode": starter,
        "xpReward": xp,
        "hints": hints,
        "referenceSolution": reference,
        "inputs": inputs,
    }


EXTRA = {
    "django": [
        problem(
            "fw-django-3", "QuerySet filter",
            "Read a number of records 'name|year' and then a minimum year. Print the names "
            "whose year is at least the minimum, in alphabetical order, one per line.",
            "# le os registos e o ano minimo; imprime os nomes\n", 40,
            ["A QuerySet filtra antes de ordenar.", "Split each record on '|' and compare the year as an integer."],
            "import sys\n\nlines = sys.stdin.read().split('\\n')\nn = int(lines[0])\n"
            "records = [(lines[1+i].split('|')[0], int(lines[1+i].split('|')[1])) for i in range(n)]\n"
            "minimum = int(lines[1+n])\n"
            "for name, year in sorted(records):\n"
            "    if year >= minimum:\n"
            "        print(name)\n",
            ["3\nAda|2020\nBruno|2018\nCarla|2022\n2021",
             "2\nZoe|1999\nAmy|2005\n2000",
             "2\nAda|2020\nBruno|2018\n2030"],
        ),
        problem(
            "fw-django-4", "Form validation",
            "Read lines of text. Print valid for a line that contains exactly one '@', a dot "
            "after it, and no spaces; invalid otherwise. Stop at an empty line.",
            "# valida cada linha como se fosse um email\n", 35,
            ["Check the position of '@' and '.' relative to it.", "An empty line ends the input."],
            "import sys\n\nfor raw in sys.stdin.read().split('\\n'):\n"
            "    line = raw.strip()\n"
            "    if line == '':\n"
            "        break\n"
            "    at = line.find('@')\n"
            "    ok = line.count('@') == 1 and at > 0 and '.' in line[at+1:] and ' ' not in line\n"
            "    print('valid' if ok else 'invalid')\n",
            ["ada@example.com\nada.example.com\n", "a@b.c\n@start.com\nx@y\n"],
        ),
    ],
    "fastapi": [
        problem(
            "fw-fastapi-3", "Status code",
            "Read an operation name (create, delete, get or update) and print the HTTP status "
            "FastAPI would normally use: create=201, delete=204, get=200, update=200, otherwise 400.",
            "# imprime o codigo de status da operacao\n", 30,
            ["A POST that creates a resource answers 201.", "A DELETE with no body answers 204."],
            "import sys\nname = sys.stdin.read().strip().split('\\n')[0]\n"
            "print({'create': 201, 'delete': 204, 'get': 200, 'update': 200}.get(name, 400))\n",
            ["create", "delete", "get", "unknown"],
        ),
        problem(
            "fw-fastapi-4", "Query string",
            "Read a query string such as page=2&sort=name and print the pairs sorted by key, "
            "separated by spaces. Ignore empty pairs.",
            "# analisa a query string e imprime os pares ordenados\n", 35,
            ["Split on '&', then on the first '='.", "Sort by key before printing."],
            "import sys\nraw = sys.stdin.read().strip()\n"
            "pairs = []\n"
            "for part in raw.split('&'):\n"
            "    if '=' in part:\n"
            "        key, value = part.split('=', 1)\n"
            "        if key:\n"
            "            pairs.append((key, value))\n"
            "print(' '.join(f'{k}={v}' for k, v in sorted(pairs)))\n",
            ["page=2&sort=name", "b=2&a=1&c=3", "q=hello%20world&page=1"],
        ),
    ],
    "aspnet": [
        problem(
            "fw-aspnet-3", "Middleware order",
            "Read N middleware names, then an incoming request. Print the order in which they "
            "run: first the names in registration order, then the same names in reverse (the "
            "response travels back up the pipeline).",
            using_csharp_starter := ("using System;\n\nclass Program {\n    static void Main() {\n"
                                     "        // imprime a ordem de execucao do pipeline\n    }\n}\n"), 45,
            ["The request goes down the list, the response comes back in reverse.", "Read the whole input first."],
            "using System;\nusing System.Linq;\n\nclass Program {\n"
            "    static void Main() {\n"
            "        var lines = Console.In.ReadToEnd().Replace(\"\\r\", \"\")\n"
            "            .Split('\\n', StringSplitOptions.RemoveEmptyEntries);\n"
            "        var names = lines.Take(Math.Min(lines.Length, int.Parse(lines[0]))).Skip(1).ToArray();\n"
            "        Console.WriteLine(string.Join(\" \", names));\n"
            "        Console.WriteLine(string.Join(\" \", names.Reverse()));\n"
            "    }\n}\n",
            ["3\nlogging\nauth\nrouting", "1\nonly", "4\na\nb\nc\nd"],
        ),
        problem(
            "fw-aspnet-4", "Results",
            "Read one of ok, created, notFound, badRequest or unauthorized and print the status "
            "code each Results helper produces.",
            using_csharp_starter, 30,
            ["Results.NotFound() is 404.", "Results.Created() is 201."],
            "using System;\n\nclass Program {\n    static void Main() {\n"
            "        var name = Console.ReadLine()?.Trim() ?? \"\";\n"
            "        var code = name switch {\n"
            "            \"ok\" => 200, \"created\" => 201, \"notFound\" => 404,\n"
            "            \"badRequest\" => 400, \"unauthorized\" => 401, _ => 500 };\n"
            "        Console.WriteLine(code);\n    }\n}\n",
            ["ok", "created", "notFound", "unauthorized"],
        ),
    ],
    "spring": [
        problem(
            "fw-spring-3", "Bean scope",
            "Read registrations 'bean=singleton|prototype' then one resolution per line. Print "
            "the instance id returned: singleton reuses its first id, prototype creates a new "
            "one each time. Ids start at 1 in creation order.",
            "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n"
            "        // imprime o id da instancia devolvida a cada resolucao\n    }\n}\n", 45,
            ["A prototype bean is a new object on every injection.", "Keep one counter for all beans."],
            "import java.util.*;\n\npublic class Main {\n"
            "    public static void main(String[] args) {\n"
            "        Scanner sc = new Scanner(System.in);\n"
            "        Map<String,String> scope = new LinkedHashMap<>();\n"
            "        Map<String,Integer> first = new HashMap<>();\n"
            "        List<String> resolves = new ArrayList<>();\n"
            "        boolean resolving = false;\n"
            "        while (sc.hasNextLine()) {\n"
            "            String line = sc.nextLine().trim();\n"
            "            if (line.isEmpty()) continue;\n"
            "            if (!resolving && line.contains(\"=\")) {\n"
            "                String[] p = line.split(\"=\", 2);\n"
            "                scope.put(p[0], p[1]);\n"
            "            } else { resolving = true; resolves.add(line); }\n"
            "        }\n"
            "        int next = 1;\n"
            "        for (String name : resolves) {\n"
            "            String s = scope.getOrDefault(name, \"singleton\");\n"
            "            if (s.equals(\"singleton\") && first.containsKey(name)) {\n"
            "                System.out.println(first.get(name));\n"
            "            } else {\n"
            "                first.put(name, next);\n"
            "                System.out.println(next);\n"
            "                next++;\n"
            "            }\n"
            "        }\n"
            "    }\n}\n",
            ["a=singleton\nb=prototype\na\nb\nb\na", "x=prototype\nx\nx"],
        ),
        problem(
            "fw-spring-4", "Request mapping",
            "Read route lines 'METHOD /path=methodName' then a request 'METHOD /path'. Print "
            "the first matching method name, or 404.",
            "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n"
            "        // le as rotas e o pedido e imprime o metodo\n    }\n}\n", 35,
            ["The request is the last line without '='.", "The first match wins."],
            "import java.util.*;\n\npublic class Main {\n"
            "    public static void main(String[] args) {\n"
            "        Scanner sc = new Scanner(System.in);\n"
            "        List<String[]> routes = new ArrayList<>();\n"
            "        String request = \"\";\n"
            "        while (sc.hasNextLine()) {\n"
            "            String line = sc.nextLine().trim();\n"
            "            if (line.isEmpty()) continue;\n"
            "            if (line.contains(\"=\")) {\n"
            "                String[] p = line.split(\"=\", 2);\n"
            "                String[] left = p[0].trim().split(\"\\\\s+\");\n"
            "                routes.add(new String[]{left[0], left[1], p[1].trim()});\n"
            "            } else request = line;\n"
            "        }\n"
            "        String[] req = request.split(\"\\\\s+\");\n"
            "        for (String[] r : routes) {\n"
            "            if (r[0].equals(req[0]) && r[1].equals(req[1])) {\n"
            "                System.out.println(r[2]);\n"
            "                return;\n"
            "            }\n"
            "        }\n"
            "        System.out.println(\"404\");\n"
            "    }\n}\n",
            ["GET /users=list\nPOST /users=create\nGET /users", "GET /a=first\nGET /a=second\nGET /a"],
        ),
    ],
    "axum": [
        problem(
            "fw-axum-3", "Shared state",
            "Handlers receive a clone of the shared state. Read the number of handlers and "
            "print how many Arc pointers exist afterwards: one for the original plus one per handler.",
            "use std::io::{self, BufRead};\n\nfn main() {\n"
            "    // imprime o numero de ponteiros Arc\n}\n", 30,
            ["Arc::clone increments a reference counter.", "The original state also holds a pointer."],
            "use std::io::{self, BufRead};\n\nfn main() {\n"
            "    let line = io::stdin().lock().lines().next().unwrap().unwrap();\n"
            "    let n: usize = line.trim().parse().unwrap();\n"
            "    println!(\"{}\", n + 1);\n}\n",
            ["0", "1", "5"],
        ),
        problem(
            "fw-axum-4", "Error mapping",
            "Read an error name (notFound, badRequest, unauthorized or internal) and print its "
            "HTTP status code: 404, 400, 401 or 500.",
            "use std::io::{self, BufRead};\n\nfn main() {\n"
            "    // imprime o codigo HTTP do erro\n}\n", 30,
            ["A custom error implements IntoResponse.", "internal maps to 500."],
            "use std::io::{self, BufRead};\n\nfn main() {\n"
            "    let name = io::stdin().lock().lines().next().unwrap().unwrap();\n"
            "    let code = match name.trim() {\n"
            "        \"notFound\" => 404, \"badRequest\" => 400, \"unauthorized\" => 401, _ => 500\n"
            "    };\n"
            "    println!(\"{}\", code);\n}\n",
            ["notFound", "badRequest", "unauthorized", "internal"],
        ),
    ],
}

# 5 frameworks novos: um por linguagem representada no separador
NEW_TRACKS = [
    {
        "frameworkId": "flask", "language": "python",
        "problems": [
            problem(
                "fw-flask-1", "Route decorator",
                "Read route declarations '@app.route(\"/path\")' one per line. Print the paths in "
                "declaration order, one per line.",
                "# extrai os caminhos dos decoradores\n", 35,
                ["The path is the text between the quotes.", "Keep declaration order."],
                "import sys, re\n\nfor line in sys.stdin.read().split('\\n'):\n"
                "    m = re.search(r'@app\\.route\\(\\s*[\\'\"]([^\\'\"]+)[\\'\"]', line)\n"
                "    if m:\n"
                "        print(m.group(1))\n",
                ["@app.route(\"/\")\n@app.route(\"/about\")", "@app.route('/health')\n# comment\n@app.route('/x')"],
            ),
            problem(
                "fw-flask-2", "Request args",
                "Read a query string and a key. Print the value for that key, or none when absent.",
                "# le a query string e a chave\n", 30,
                ["Use the same parsing as a query string in any framework.", "Only the first occurrence matters."],
                "import sys\n\nlines = sys.stdin.read().split('\\n')\n"
                "raw, key = lines[0].strip(), lines[1].strip()\n"
                "found = 'none'\n"
                "for part in raw.split('&'):\n"
                "    if '=' in part:\n"
                "        k, v = part.split('=', 1)\n"
                "        if k == key:\n"
                "            found = v\n"
                "            break\n"
                "print(found)\n",
                ["a=1&b=2\nb", "a=1&a=2\na", "a=1\nz"],
            ),
        ],
    },
    {
        "frameworkId": "blazor", "language": "csharp",
        "problems": [
            problem(
                "fw-blazor-1", "Component parameters",
                "Read component declarations 'Name=[Parameter]' and print the names of the "
                "components whose property is a parameter, in declaration order.",
                using_csharp_starter, 35,
                ["The marker lives in square brackets.", "Print one name per line."],
                "using System;\nusing System.Linq;\n\nclass Program {\n"
                "    static void Main() {\n"
                "        foreach (var line in Console.In.ReadToEnd().Replace(\"\\r\", \"\")\n"
                "            .Split('\\n', StringSplitOptions.RemoveEmptyEntries)) {\n"
                "            if (line.Contains(\"[Parameter]\"))\n"
                "                Console.WriteLine(line.Split('=')[0].Trim());\n"
                "        }\n    }\n}\n",
                ["Title=[Parameter]\nCount=plain\nItems=[Parameter]", "Only=plain"],
            ),
            problem(
                "fw-blazor-2", "Render count",
                "Read N state changes and print how many renders occur: the initial render plus "
                "one per change, except changes whose value is unchanged (reported as 'same').",
                using_csharp_starter, 35,
                ["Blazor re-renders when a parameter value changes.", "The first render always happens."],
                "using System;\nusing System.Linq;\n\nclass Program {\n"
                "    static void Main() {\n"
                "        var lines = Console.In.ReadToEnd().Replace(\"\\r\", \"\")\n"
                "            .Split('\\n', StringSplitOptions.RemoveEmptyEntries);\n"
                "        int renders = 1;\n"
                "        foreach (var line in lines.Skip(1))\n"
                "            if (!line.Equals(\"same\", StringComparison.OrdinalIgnoreCase)) renders++;\n"
                "        Console.WriteLine(renders);\n    }\n}\n",
                ["3\nchange\nchange\nsame", "1\nsame", "2\nchange\nchange"],
            ),
        ],
    },
    {
        "frameworkId": "quarkus", "language": "java",
        "problems": [
            problem(
                "fw-quarkus-1", "Config value",
                "Read config lines 'key=value' and then a key. Print its value, or missing.",
                "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n"
                "        // le a configuracao e imprime o valor da chave\n    }\n}\n", 30,
                ["Config comes from application.properties.", "Split on the first '='."],
                "import java.util.*;\n\npublic class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        Map<String,String> cfg = new LinkedHashMap<>();\n"
                "        String key = null;\n"
                "        while (sc.hasNextLine()) {\n"
                "            String line = sc.nextLine().trim();\n"
                "            if (line.isEmpty()) continue;\n"
                "            if (line.contains(\"=\")) {\n"
                "                String[] p = line.split(\"=\", 2);\n"
                "                cfg.put(p[0], p[1]);\n"
                "            } else key = line;\n"
                "        }\n"
                "        System.out.println(cfg.getOrDefault(key, \"missing\"));\n"
                "    }\n}\n",
                ["quarkus.http.port=8080\nname=demo\nname", "a=1\nz"],
            ),
            problem(
                "fw-quarkus-2", "REST resource",
                "Read mappings 'METHOD /path=methodName' and a request. Print the first matching "
                "method name, or 404.",
                "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n"
                "        // encaminha o pedido para o metodo certo\n    }\n}\n", 35,
                ["Quarkus uses the same verb+path matching as JAX-RS.", "The first mapping wins."],
                "import java.util.*;\n\npublic class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        List<String[]> routes = new ArrayList<>();\n"
                "        String req = \"\";\n"
                "        while (sc.hasNextLine()) {\n"
                "            String line = sc.nextLine().trim();\n"
                "            if (line.isEmpty()) continue;\n"
                "            if (line.contains(\"=\")) {\n"
                "                String[] p = line.split(\"=\", 2);\n"
                "                String[] left = p[0].trim().split(\"\\\\s+\");\n"
                "                routes.add(new String[]{left[0], left[1], p[1].trim()});\n"
                "            } else req = line;\n"
                "        }\n"
                "        String[] r = req.split(\"\\\\s+\");\n"
                "        for (String[] route : routes)\n"
                "            if (route[0].equals(r[0]) && route[1].equals(r[1])) {\n"
                "                System.out.println(route[2]);\n"
                "                return;\n"
                "            }\n"
                "        System.out.println(\"404\");\n"
                "    }\n}\n",
                ["GET /items=list\nPOST /items=add\nGET /items", "GET /x=a\nGET /y"],
            ),
        ],
    },
    {
        "frameworkId": "actix", "language": "rust",
        "problems": [
            problem(
                "fw-actix-1", "Web data",
                "Read the number of handlers and print how many shared state handles exist "
                "after cloning one for each handler: one original plus one per handler.",
                "use std::io::{self, BufRead};\n\nfn main() {\n"
                "    // imprime o numero de handles partilhados\n}\n", 30,
                ["Data<T> is wrapped in Arc internally.", "The original handle counts too."],
                "use std::io::{self, BufRead};\n\nfn main() {\n"
                "    let line = io::stdin().lock().lines().next().unwrap().unwrap();\n"
                "    let n: usize = line.trim().parse().unwrap();\n"
                "    println!(\"{}\", n + 1);\n}\n",
                ["0", "2", "7"],
            ),
            problem(
                "fw-actix-2", "Extractor order",
                "An extractor that reads the body must come last. Read extractor names one per "
                "line and print ok when the body extractor (Json or Bytes) is the last one or "
                "absent, and error otherwise.",
                "use std::io::{self, BufRead};\n\nfn main() {\n"
                "    // valida a ordem dos extractores\n}\n", 35,
                ["Path and Query do not touch the body.", "Json consumes the body and must be last."],
                "use std::io::{self, BufRead};\n\nfn main() {\n"
                "    let names: Vec<String> = io::stdin().lock().lines().map(|l| l.unwrap())\n"
                "        .map(|s| s.trim().to_string()).filter(|s| !s.is_empty()).collect();\n"
                "    let body_pos = names.iter().position(|n| n == \"Json\" || n == \"Bytes\");\n"
                "    let ok = match body_pos {\n"
                "        None => true,\n"
                "        Some(i) => i + 1 == names.len(),\n"
                "    };\n"
                "    println!(\"{}\", if ok { \"ok\" } else { \"error\" });\n}\n",
                ["Path\nQuery\nJson", "Json\nPath", "Path\nQuery"],
            ),
        ],
    },
    {
        "frameworkId": "qt", "language": "cpp",
        "problems": [
            problem(
                "fw-qt-1", "Signal and slot",
                "Read connections 'signal=slot' and then an emitted signal. Print the slot "
                "connected to it, or none.",
                "using namespace std;\n\n// le as ligacoes e imprime o slot chamado\n", 35,
                ["A signal can have several slots; print the first one here.", "The emitted signal is the last line."],
                "using namespace std;\n#include <iostream>\n#include <map>\n#include <string>\n\n"
                "int main() {\n"
                "    map<string, string> slots;\n"
                "    string line, emitted;\n"
                "    while (getline(cin, line)) {\n"
                "        if (line.empty()) continue;\n"
                "        auto pos = line.find('=');\n"
                "        if (pos != string::npos) slots[line.substr(0, pos)] = line.substr(pos + 1);\n"
                "        else emitted = line;\n"
                "    }\n"
                "    cout << (slots.count(emitted) ? slots[emitted] : string(\"none\")) << endl;\n"
                "}\n",
                ["clicked=save\nclosed=quit\nclicked", "pressed=fire\nreleased"],
            ),
            problem(
                "fw-qt-2", "Event order",
                "Read N queued events 'priority:name' and print the names processed from highest "
                "priority to lowest, keeping declaration order for ties (stable sort).",
                "using namespace std;\n\n// ordena os eventos por prioridade\n", 40,
                ["An event loop drains the highest priority first.", "Use stable_sort to keep ties in order."],
                "using namespace std;\n#include <algorithm>\n#include <iostream>\n#include <string>\n#include <vector>\n\n"
                "struct Event { int p; string name; };\n\n"
                "int main() {\n"
                "    int n;\n"
                "    cin >> n;\n"
                "    vector<Event> events;\n"
                "    for (int i = 0; i < n; ++i) {\n"
                "        string line;\n"
                "        cin >> line;\n"
                "        auto pos = line.find(':');\n"
                "        events.push_back({stoi(line.substr(0, pos)), line.substr(pos + 1)});\n"
                "    }\n"
                "    stable_sort(events.begin(), events.end(),\n"
                "                [](const Event& a, const Event& b) { return a.p > b.p; });\n"
                "    for (size_t i = 0; i < events.size(); ++i) {\n"
                "        if (i) cout << ' ';\n"
                "        cout << events[i].name;\n"
                "    }\n"
                "    cout << endl;\n"
                "}\n",
                ["3\n1:low\n5:high\n5:alsoHigh", "2\n0:a\n9:b"],
            ),
        ],
    },
    {
        "frameworkId": "laravel", "language": "php",
        "problems": [
            problem(
                "fw-laravel-1", "URL resolver",
                "Laravel routes a request by matching the path against the patterns in routes/web.php. "
                "Read N patterns (one per line) and then a path. Print the first pattern that "
                "matches, followed by its captured parameters as name=value pairs separated by "
                "spaces. <int:name> captures digits; <str:name> captures anything without a slash. "
                "Print 404 when nothing matches.",
                "<?php\n\n// le a entrada, resolve a rota e imprime o resultado\n", 40,
                ["Turn each pattern into a regular expression, keeping the converters in order.",
                 "Compare the patterns in the order they were given - the first match wins."],
                LARAVEL_1,
                ["3\narticles/<int:pk>/\narticles/new/\nabout/\narticles/42/",
                 "2\nusers/<int:id>/\nusers/me/\nusers/me/",
                 "1\nsearch/<str:q>\nsearch/hello world",
                 "2\nfiles/<str:name>\nfiles/a/b\n"],
            ),
            problem(
                "fw-laravel-2", "Blade render",
                "A Blade template renders {{ name }} placeholders from a context. Read a template "
                "line, then context lines in the form name=value. Print the rendered line: every "
                "placeholder that has a value is replaced, an unknown placeholder is left as it is.",
                "<?php\n\n// le o template e o contexto e imprime o resultado\n", 35,
                ["preg_replace_callback lets you decide per placeholder.",
                 "Split each context line on the first '=' only - values may contain '='."],
                LARAVEL_2,
                ["Hello {{ name }}, you are {{ age }}!\nname=Ada\nage=36",
                 "Total: {{ total }} {{ currency }}\ntotal=42",
                 "No placeholders here\nname=Ada",
                 "{{ a }}{{ b }}\na=1\nb=2"],
            ),
            problem(
                "fw-laravel-3", "Container resolution",
                "A container builds a bean by building its dependencies first. Read lines "
                "'bean=dep1,dep2' and then the bean to create. Print the creation order, one bean "
                "per line, dependencies before the bean that needs them. Print error when a "
                "dependency is unknown or the graph has a cycle.",
                "<?php\n\n// resolve o grafo de dependencias\n", 45,
                ["Resolve depth-first and add a bean only after its dependencies.",
                 "Keep a visiting set to detect a cycle instead of recursing forever."],
                LARAVEL_3,
                ["service=repository\nrepository=connection\nconnection=\nservice",
                 "a=b\nb=a\na",
                 "handler=repo\nrepo=missing\nhandler",
                 "solo=\nsolo"],
            ),
            problem(
                "fw-laravel-4", "Form validation",
                "A form request validates input. Read rule lines 'field=type' (int, required or "
                "alpha) and then value lines 'field=value'. Print valid when all pass, otherwise "
                "print 'invalid: field' for the first failing field in rule order.",
                "<?php\n\n// valida o formulario\n", 35,
                ["required means non-empty, int means a whole number, alpha means letters only.",
                 "Fields are checked in the order the rules were declared."],
                LARAVEL_4,
                ["name=required\nage=int\nname=Ada\nage=36",
                 "name=required\nage=int\nname=\nage=36",
                 "name=alpha\nage=int\nname=Ada3\nage=36",
                 "name=required\nage=int\nname=Ada\nage=abc"],
            ),
        ],
    },
    {
        "frameworkId": "symfony", "language": "php",
        "problems": [
            problem(
                "fw-symfony-1", "Router",
                "Symfony routes a request by matching the method and the path. Read route lines "
                "'METHOD /path=handler' and then a request line 'METHOD /path'. Print the handler "
                "of the first matching route, or 404. Paths match exactly.",
                "<?php\n\n// le as rotas e o pedido e imprime o handler ou 404\n", 40,
                ["Split a route line on the first '=' - the left side is the method and the path.",
                 "The request is the last line without '='."],
                SYMFONY_1,
                ["GET /users=list_users\nPOST /users=create_user\nGET /users",
                 "GET /health=health\nPOST /health=write_health\nPOST /health",
                 "GET /a=first\nGET /a=second\nGET /a",
                 "GET /x=handler\nGET /y"],
            ),
            problem(
                "fw-symfony-2", "Twig render",
                "A Twig template renders {{ name }} placeholders from a context. Read a template "
                "line, then context lines in the form name=value. Print the rendered line: every "
                "placeholder that has a value is replaced, an unknown placeholder is left as it is.",
                "<?php\n\n// le o template e o contexto e imprime o resultado\n", 35,
                ["preg_replace_callback lets you decide per placeholder.",
                 "Split each context line on the first '=' only - values may contain '='."],
                SYMFONY_2,
                ["Hello {{ name }}, you are {{ age }}!\nname=Ada\nage=36",
                 "Total: {{ total }} {{ currency }}\ntotal=42",
                 "No placeholders here\nname=Ada",
                 "{{ a }}{{ b }}\na=1\nb=2"],
            ),
            problem(
                "fw-symfony-3", "Service resolution",
                "A container builds a service by building its dependencies first. Read lines "
                "'service=dep1,dep2' and then the service to create. Print the creation order, "
                "one service per line, dependencies before the service that needs them. Print "
                "error when a dependency is unknown or the graph has a cycle.",
                "<?php\n\n// resolve o grafo de servicos\n", 45,
                ["Resolve depth-first and add a service only after its dependencies.",
                 "Keep a visiting set to detect a cycle instead of recursing forever."],
                SYMFONY_3,
                ["service=repository\nrepository=connection\nconnection=\nservice",
                 "a=b\nb=a\na",
                 "handler=repo\nrepo=missing\nhandler",
                 "solo=\nsolo"],
            ),
            problem(
                "fw-symfony-4", "Event dispatcher",
                "An event dispatcher calls listeners sorted by priority. Read listener lines "
                "'name=priority' and then an event name. Print the listener names in call order "
                "(highest priority first, ties broken by declaration order), separated by spaces, "
                "or none when there are no listeners.",
                "<?php\n\n// ordena os listeners por prioridade\n", 35,
                ["Sort by priority descending; keep declaration order on ties.",
                 "The event name is the last line without '='."],
                SYMFONY_4,
                ["log=1\naudit=3\nnotify=3\nevent",
                 "a=5\nb=1\nevent",
                 "single=10\nevent",
                 "x=2\ny=2\nevent"],
            ),
        ],
    },
]

def run_cpp(code: str, stdin: str) -> str:
    import os
    import shutil
    import subprocess
    import tempfile

    # O exe do MinGW precisa das DLLs (libstdc++ & c.) que vivem ao lado do
    # compilador: a pasta do g++ entra no PATH do run, como no LocalCodeRunner.
    gpp = shutil.which("g++") or shutil.which("g++.exe")
    if not gpp:
        raise SystemExit("g++ nao encontrado")
    env = dict(os.environ)
    env["PATH"] = str(Path(gpp).parent) + os.pathsep + env.get("PATH", "")

    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "main.cpp"
        src.write_text(code, encoding="utf-8")
        exe = Path(tmp) / "main.exe"
        build = subprocess.run([gpp, str(src), "-o", str(exe)], capture_output=True, timeout=120)
        if build.returncode != 0:
            raise SystemExit(f"g++ falhou:\n{build.stderr.decode('utf-8', 'replace')}")
        # stdin/text-mode como os restantes runs historicos: a leitura normaliza
        # o carriage-return+newline que o endl do C++ escreve, sem alterar as
        # saidas ja validadas.
        proc = subprocess.run([str(exe)], input=stdin,
                              capture_output=True, text=True, timeout=20, encoding="utf-8", env=env)
    if proc.returncode != 0:
        raise SystemExit(f"cpp falhou:\n{proc.stderr}")
    return proc.stdout


RUNNERS["cpp"] = run_cpp

SQL_SCHEMA = SCHEMA.read_text(encoding="utf-8")


def run_sql(query: str, stdin: str) -> str:
    # o SqlRunner substitui ':input' pelo texto do caso de teste antes de correr
    conn = sqlite3.connect(":memory:")
    conn.executescript(SQL_SCHEMA)
    rows = conn.execute(query.replace(":input", stdin)).fetchall()
    conn.close()
    if not rows:
        return ""
    lines = []
    for row in rows:
        lines.append("\t".join("NULL" if v is None else str(v) for v in row))
    return "\n".join(lines) + "\n"


SQL_PROBLEMS = [
    problem(
        "fw-pg-1", "Total per customer",
        "Using the bundled schema, write a query that returns each customer's name and the sum "
        "of their order amounts, ordered by name. Columns: name, total.",
        "-- escreve aqui a tua consulta SQL\n", 45,
        ["GROUP BY the customer name.", "ORDER BY name ascending."],
        "SELECT c.name, SUM(o.amount) AS total\n"
        "FROM customers c JOIN orders o ON o.customer_id = c.id\n"
        "GROUP BY c.name\n"
        "ORDER BY c.name;",
        [""],
    ),
    problem(
        "fw-pg-2", "Customers in Lisbon",
        "Write a query returning the names of customers whose city is Lisbon, alphabetically.",
        "-- escreve aqui a tua consulta SQL\n", 35,
        ["WHERE city = 'Lisbon'.", "ORDER BY name."],
        "SELECT name FROM customers WHERE city = 'Lisbon' ORDER BY name;",
        [""],
    ),
    problem(
        "fw-pg-3", "Orders above average",
        "Write a query returning the ids of orders whose amount is above the average amount of "
        "all orders, ordered by id.",
        "-- escreve aqui a tua consulta SQL\n", 40,
        ["A scalar subquery can compute the average.", "Compare amount > (SELECT AVG(amount) FROM orders)."],
        "SELECT id FROM orders WHERE amount > (SELECT AVG(amount) FROM orders) ORDER BY id;",
        [""],
    ),
    problem(
        "fw-pg-4", "Count by status",
        "Write a query returning each status and the number of orders with that status, "
        "ordered by status.",
        "-- escreve aqui a tua consulta SQL\n", 40,
        ["GROUP BY status.", "COUNT(*) counts rows in each group."],
        "SELECT status, COUNT(*) AS n FROM orders GROUP BY status ORDER BY status;",
        [""],
    ),
    problem(
        "fw-pg-5", "Never ordered",
        "Write a query returning the names of customers who have no orders, alphabetically.",
        "-- escreve aqui a tua consulta SQL\n", 45,
        ["LEFT JOIN then IS NULL on the right side.", "NOT IN with a subquery also works."],
        "SELECT c.name FROM customers c\n"
        "LEFT JOIN orders o ON o.customer_id = c.id\n"
        "WHERE o.id IS NULL\n"
        "ORDER BY c.name;",
        [""],
    ),
]

# Exercicios contra o dataset sintetico (categories/products/order_items,
# orders.order_date, customers.email). Ver tools/build-sql-dataset.py.
SQL_EXTRA = [
    problem(
        "fw-pg-6", "Revenue per category",
        "Write a query returning each category's name and the revenue of the products sold in "
        "it (order_items.quantity times products.price), from highest to lowest revenue. "
        "Columns: name, revenue.",
        "-- escreve aqui a tua consulta SQL\n", 50,
        [
            "Join categories to products and products to order_items.",
            "SUM(quantity * price) is the revenue; ties break by category name.",
        ],
        "SELECT cat.name, SUM(i.quantity * p.price) AS revenue\n"
        "FROM categories cat\n"
        "JOIN products p ON p.category_id = cat.id\n"
        "JOIN order_items i ON i.product_id = p.id\n"
        "GROUP BY cat.name\n"
        "ORDER BY revenue DESC, cat.name;",
        [""],
    ),
    problem(
        "fw-pg-7", "Orders in a window",
        "Write a query returning the id and date of the orders placed on or after the given "
        "date, ordered by date then id. The date of each test case is substituted for :input "
        "in your query (format YYYY-MM-DD). Columns: id, order_date.",
        "-- escreve aqui a tua consulta SQL; :input é substituido pela data do caso\n", 40,
        [
            "The substitution is textual: write :input inside quotes, as in >= ':input'.",
            "ISO dates in text compare like numbers; ORDER BY date, then id.",
        ],
        "SELECT id, order_date FROM orders WHERE order_date >= ':input'\n"
        "ORDER BY order_date, id;",
        ["2024-04-01", "2024-01-01", "2024-06-01"],
    ),
    problem(
        "fw-pg-8", "Never ordered products",
        "Write a query returning the names of the products that appear in no order item, "
        "alphabetically.",
        "-- escreve aqui a tua consulta SQL\n", 40,
        [
            "NOT IN with a subquery over order_items is the direct reading.",
            "A LEFT JOIN ... IS NULL over order_items gives the same names.",
        ],
        "SELECT name FROM products\n"
        "WHERE id NOT IN (SELECT product_id FROM order_items)\n"
        "ORDER BY name;",
        [""],
    ),
    problem(
        "fw-pg-9", "Customers without email",
        "Write a query returning the id and name of the customers who have not registered an "
        "email, ordered by id. Columns: id, name.",
        "-- escreve aqui a tua consulta SQL\n", 35,
        [
            "A missing email is NULL, and NULL never equals anything: use IS NULL.",
            "Do not use = NULL - it is always unknown in SQL.",
        ],
        "SELECT id, name FROM customers WHERE email IS NULL ORDER BY id;",
        [""],
    ),
    problem(
        "fw-pg-10", "Orders with several items",
        "Write a query returning the id of every order that contains more than one order item, "
        "together with the number of items, ordered by id. Columns: order_id, items.",
        "-- escreve aqui a tua consulta SQL\n", 45,
        [
            "GROUP BY the order id and COUNT(*) the items.",
            "HAVING filters the groups, the way WHERE filters the rows.",
        ],
        "SELECT order_id, COUNT(*) AS items FROM order_items\n"
        "GROUP BY order_id\n"
        "HAVING COUNT(*) > 1\n"
        "ORDER BY order_id;",
        [""],
    ),
    problem(
        "fw-pg-11", "Paying customers per city",
        "Write a query returning each city and the number of distinct customers who have at "
        "least one paid order, from most to fewest customers (ties by city name). "
        "Columns: city, customers.",
        "-- escreve aqui a tua consulta SQL\n", 50,
        [
            "COUNT(DISTINCT customer_id) counts a customer once, however many paid orders.",
            "Filter the rows with WHERE status = 'paid' before grouping.",
        ],
        "SELECT c.city, COUNT(DISTINCT o.customer_id) AS customers\n"
        "FROM customers c\n"
        "JOIN orders o ON o.customer_id = c.id\n"
        "WHERE o.status = 'paid'\n"
        "GROUP BY c.city\n"
        "ORDER BY customers DESC, c.city;",
        [""],
    ),
]


def materialise(track: dict, runner) -> dict:
    problems = []
    for raw in track["problems"]:
        cases = []
        for stdin in raw["inputs"]:
            expected = runner(raw["referenceSolution"], stdin)
            cases.append({"input": stdin, "expectedOutput": expected})
        problems.append({
            "id": raw["id"],
            "title": raw["title"],
            "description": raw["description"],
            "starterCode": raw["starterCode"],
            "xpReward": raw["xpReward"],
            "testCases": cases,
            "hints": raw["hints"],
            "referenceSolution": raw["referenceSolution"],
        })
    result = {"frameworkId": track["frameworkId"], "language": track["language"]}
    if track.get("runner"):
        result["runner"] = track["runner"]
    result["problems"] = problems
    return result


def main() -> None:
    data = json.loads(OUT.read_text(encoding="utf-8"))
    by_id = {t["frameworkId"]: t for t in data["tracks"]}

    # 2 problemas novos para cada track existente
    for track_id, additions in EXTRA.items():
        track = by_id[track_id]
        known = {p["id"] for p in track["problems"]}
        for raw in additions:
            if raw["id"] in known:
                continue
            cases = []
            for stdin in raw["inputs"]:
                cases.append({
                    "input": stdin,
                    "expectedOutput": RUNNERS[track["language"]](raw["referenceSolution"], stdin),
                })
            track["problems"].append({
                "id": raw["id"], "title": raw["title"], "description": raw["description"],
                "starterCode": raw["starterCode"], "xpReward": raw["xpReward"],
                "testCases": cases, "hints": raw["hints"], "referenceSolution": raw["referenceSolution"],
            })
            print(f"+ {raw['id']}")

    # PostgreSQL passa a ter exercicios SQL executaveis
    if "postgresql" not in by_id:
        pg = materialise({"frameworkId": "postgresql", "language": "python", "runner": "sql",
                          "problems": SQL_PROBLEMS}, run_sql)
        by_id["postgresql"] = pg
        data["tracks"].append(pg)
        print("+ track postgresql (sql)")

    # SQL: as definicoes do gerador mandam (texto, dicas e referencia) e as
    # saidas derivam sempre do schema.sql atual (build-sql-dataset.py)
    pg = by_id.get("postgresql")
    if pg is not None:
        definitions = {raw["id"]: raw for raw in SQL_PROBLEMS + SQL_EXTRA}
        for problem in pg["problems"]:
            raw = definitions.get(problem["id"])
            if raw is None:
                continue
            problem.update({
                "title": raw["title"],
                "description": raw["description"],
                "starterCode": raw["starterCode"],
                "xpReward": raw["xpReward"],
                "testCases": [{"input": stdin,
                               "expectedOutput": run_sql(raw["referenceSolution"], stdin)}
                              for stdin in raw["inputs"]],
                "hints": raw["hints"],
                "referenceSolution": raw["referenceSolution"],
            })
            print(f"= {problem['id']:<12} derivado do schema.sql")
        known = {p["id"] for p in pg["problems"]}
        for raw in SQL_EXTRA:
            if raw["id"] in known:
                continue
            pg["problems"].append({
                "id": raw["id"], "title": raw["title"], "description": raw["description"],
                "starterCode": raw["starterCode"], "xpReward": raw["xpReward"],
                "testCases": [{"input": stdin,
                               "expectedOutput": run_sql(raw["referenceSolution"], stdin)}
                              for stdin in raw["inputs"]],
                "hints": raw["hints"], "referenceSolution": raw["referenceSolution"],
            })
            print(f"+ {raw['id']}")

    # 5 frameworks novos, um por linguagem
    for track in NEW_TRACKS:
        if track["frameworkId"] in by_id:
            continue
        built = materialise(track, RUNNERS[track["language"]])
        by_id[track["frameworkId"]] = built
        data["tracks"].append(built)
        print(f"+ track {track['frameworkId']}")

    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"total: {len(data['tracks'])} tracks, "
          f"{sum(len(t['problems']) for t in data['tracks'])} problemas, "
          f"{sum(len(p['testCases']) for t in data['tracks'] for p in t['problems'])} casos")


if __name__ == "__main__":
    main()
