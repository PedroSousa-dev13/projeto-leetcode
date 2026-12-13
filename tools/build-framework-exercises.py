#!/usr/bin/env python3
"""Gera Content/framework-exercises.json.

Os exercicios de frameworks correm no mesmo judge dos das linguagens: por isso
usam so a biblioteca-padrao e ensinam o *mecanismo* do framework (resolver uma
rota, injectar dependencias, extrair parametros) em vez de o framework em si.

A saida esperada de cada caso e calculada correndo a solucao de referencia
na linguagem do track - nunca escrita a mao.

Uso:  python tools/build-framework-exercises.py
Requer: python, javac/java, dotnet, rustc no PATH.
"""

from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "CodeQuest" / "Content" / "framework-exercises.json"

CS_PROJ = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net8.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <AssemblyName>App</AssemblyName>
  </PropertyGroup>
</Project>
"""

TRACKS = [
    {
        "frameworkId": "django",
        "language": "python",
        "problems": [
            {
                "id": "fw-django-1",
                "title": "URL resolver",
                "description": (
                    "Django routes a request by matching the path against the patterns in urls.py. "
                    "Read N patterns (one per line) and then a path. Print the first pattern that "
                    "matches, followed by its captured parameters as name=value pairs separated by "
                    "spaces. <int:name> captures digits and prints an integer; <str:name> captures "
                    "anything without a slash. Print 404 when nothing matches."
                ),
                "xpReward": 40,
                "hints": [
                    "Turn each pattern into a regular expression, keeping the converters in order.",
                    "Compare the patterns in the order they were given - the first match wins.",
                ],
                "starterCode": (
                    "import re\nimport sys\n\n"
                    "# le a entrada, resolve a rota e imprime o resultado\n"
                ),
                "referenceSolution": (
                    "import re\nimport sys\n\n"
                    "def compile_pattern(p):\n"
                    "    parts = []\n"
                    "    names = []\n"
                    "    i = 0\n"
                    "    while i < len(p):\n"
                    "        if p[i] == '<':\n"
                    "            j = p.index('>', i)\n"
                    "            conv, name = p[i + 1:j].split(':')\n"
                    "            names.append((name, conv))\n"
                    "            parts.append(r'(\\d+)' if conv == 'int' else r'([^/]+)')\n"
                    "            i = j + 1\n"
                    "        else:\n"
                    "            j = p.find('<', i)\n"
                    "            if j == -1:\n"
                    "                j = len(p)\n"
                    "            parts.append(re.escape(p[i:j]))\n"
                    "            i = j\n"
                    "    return re.compile('^' + ''.join(parts) + '$'), names\n\n"
                    "lines = sys.stdin.read().split('\\n')\n"
                    "n = int(lines[0])\n"
                    "raw_patterns = lines[1:1 + n]\n"
                    "path = lines[1 + n].strip()\n"
                    "compiled = [compile_pattern(p) for p in raw_patterns]\n\n"
                    "for raw, (rx, names) in zip(raw_patterns, compiled):\n"
                    "    m = rx.match(path)\n"
                    "    if m:\n"
                    "        out = [raw]\n"
                    "        for (name, conv), value in zip(names, m.groups()):\n"
                    "            out.append(f'{name}={int(value) if conv == \"int\" else value}')\n"
                    "        print(' '.join(out))\n"
                    "        break\n"
                    "else:\n"
                    "    print('404')\n"
                ),
                "inputs": [
                    "3\narticles/<int:pk>/\narticles/new/\nabout/\narticles/42/",
                    "2\nusers/<int:id>/\nusers/me/\nusers/me/",
                    "1\nsearch/<str:q>\nsearch/hello world",
                    "2\nfiles/<str:name>\nfiles/a/b\n",
                ],
            },
            {
                "id": "fw-django-2",
                "title": "Template render",
                "description": (
                    "A template renders {{ name }} placeholders from a context. Read a template "
                    "line, then context lines in the form name=value. Print the rendered line: "
                    "every placeholder that has a value is replaced, an unknown placeholder is left "
                    "as it is, and context entries nobody asked for are ignored."
                ),
                "xpReward": 35,
                "hints": [
                    "re.sub with a function lets you decide per placeholder.",
                    "Split each context line on the first '=' only - values may contain '='.",
                ],
                "starterCode": "import re\nimport sys\n\n# le o template e o contexto e imprime o resultado\n",
                "referenceSolution": (
                    "import re\nimport sys\n\n"
                    "lines = sys.stdin.read().split('\\n')\n"
                    "template = lines[0]\n"
                    "ctx = {}\n"
                    "for line in lines[1:]:\n"
                    "    if '=' in line:\n"
                    "        key, value = line.split('=', 1)\n"
                    "        ctx[key.strip()] = value\n\n"
                    "print(re.sub(r'\\{\\{\\s*(\\w+)\\s*\\}\\}', lambda m: ctx.get(m.group(1), m.group(0)), template))\n"
                ),
                "inputs": [
                    "Hello {{ name }}, you are {{ age }}!\nname=Ada\nage=36",
                    "Total: {{ total }} {{ currency }}\ntotal=42",
                    "No placeholders here\nname=Ada",
                    "{{ a }}{{ b }}\na=1\nb=2",
                ],
            },
        ],
    },
    {
        "frameworkId": "fastapi",
        "language": "python",
        "problems": [
            {
                "id": "fw-fastapi-1",
                "title": "Path validation",
                "description": (
                    "FastAPI validates a path parameter from its type annotation. Read a route with "
                    "exactly one parameter, the declared type (int or str) and a path. Print "
                    "'200 <value>' when the segment converts (int must be a whole number, str "
                    "accepts anything without a slash) or '422 <route>' when it does not."
                ),
                "xpReward": 40,
                "hints": [
                    "Cut the prefix and the suffix around the parameter, then validate what is left.",
                    "An int parameter rejects '4.2' and 'abc' - both are 422.",
                ],
                "starterCode": "import re\nimport sys\n\n# le rota, tipo e caminho; imprime 200 <valor> ou 422 <rota>\n",
                "referenceSolution": (
                    "import re\nimport sys\n\n"
                    "lines = [l.strip() for l in sys.stdin.read().split('\\n') if l.strip()]\n"
                    "route, kind, path = lines[0], lines[1], lines[2]\n"
                    "m = re.match(r'^(.*)\\{(\\w+)\\}(.*)$', route)\n"
                    "prefix, name, suffix = m.group(1), m.group(2), m.group(3)\n\n"
                    "if not path.startswith(prefix) or not path.endswith(suffix):\n"
                    "    print(f'422 {route}')\n"
                    "else:\n"
                    "    end = len(path) - len(suffix) if suffix else len(path)\n"
                    "    raw = path[len(prefix):end]\n"
                    "    if '/' in raw or raw == '':\n"
                    "        print(f'422 {route}')\n"
                    "    elif kind == 'int':\n"
                    "        try:\n"
                    "            print(f'200 {int(raw)}')\n"
                    "        except ValueError:\n"
                    "            print(f'422 {route}')\n"
                    "    else:\n"
                    "        print(f'200 {raw}')\n"
                ),
                "inputs": [
                    "/items/{item_id}\nint\n/items/42",
                    "/items/{item_id}\nint\n/items/abc",
                    "/users/{name}\nstr\n/users/ada",
                    "/items/{item_id}\nint\n/items/4.2",
                ],
            },
            {
                "id": "fw-fastapi-2",
                "title": "Dependency chain",
                "description": (
                    "A dependency may depend on other dependencies. Read lines 'name=dep1,dep2' and "
                    "print the creation order: every dependency is created after the ones it needs. "
                    "When two beans are independent, keep the order they were declared in."
                ),
                "xpReward": 45,
                "hints": [
                    "Resolve depth-first and append a bean only after its dependencies.",
                    "A bean may be listed as a dependency before it is declared - keep the map and resolve on demand.",
                ],
                "starterCode": "import sys\n\n# le as dependencias e imprime a ordem de criacao\n",
                "referenceSolution": (
                    "import sys\n\n"
                    "deps = {}\n"
                    "for line in sys.stdin.read().split('\\n'):\n"
                    "    if '=' not in line:\n"
                    "        continue\n"
                    "    name, rest = line.split('=', 1)\n"
                    "    deps[name.strip()] = [d.strip() for d in rest.split(',') if d.strip()]\n\n"
                    "done = []\n\n"
                    "def resolve(name):\n"
                    "    if name in done:\n"
                    "        return\n"
                    "    for dep in deps.get(name, []):\n"
                    "        resolve(dep)\n"
                    "    done.append(name)\n\n"
                    "for name in list(deps):\n"
                    "    resolve(name)\n\n"
                    "print(' '.join(done))\n"
                ),
                "inputs": [
                    "session=engine\nengine=\nrepo=session",
                    "a=\nb=a\nc=b",
                    "handler=repo,config\nrepo=db\ndb=\nconfig=",
                    "solo=",
                ],
            },
        ],
    },
    {
        "frameworkId": "aspnet",
        "language": "csharp",
        "problems": [
            {
                "id": "fw-aspnet-1",
                "title": "Service lifetimes",
                "description": (
                    "A container creates instances on demand. Read registrations 'name=lifetime' "
                    "(singleton or transient) and then one resolve per line. Print the id of the "
                    "instance returned, numbered in creation order starting at 1: a singleton "
                    "reuses its first instance, a transient always creates a new one. Print ? for "
                    "an unknown name."
                ),
                "xpReward": 40,
                "hints": [
                    "Read the whole input, then split registrations from resolutions at the first line without '='.",
                    "A transient must not overwrite the id a singleton is holding - keep the lifetime next to the id.",
                ],
                "starterCode": (
                    "using System;\nusing System.Collections.Generic;\n\n"
                    "class Program\n{\n    static void Main()\n    {\n"
                    "        // le os registos e as resolucoes e imprime o id de cada instancia\n"
                    "    }\n}\n"
                ),
                "referenceSolution": (
                    "using System;\nusing System.Collections.Generic;\n\n"
                    "class Program\n{\n"
                    "    static void Main()\n    {\n"
                    "        var lines = Console.In.ReadToEnd().Replace(\"\\r\", \"\")\n"
                    "            .Split('\\n', StringSplitOptions.RemoveEmptyEntries);\n"
                    "        var lifetime = new Dictionary<string, string>();\n"
                    "        var instances = new Dictionary<string, int>();\n"
                    "        int next = 1;\n"
                    "        int i = 0;\n\n"
                    "        for (; i < lines.Length && lines[i].Contains('='); i++)\n"
                    "        {\n"
                    "            var parts = lines[i].Split('=');\n"
                    "            lifetime[parts[0].Trim()] = parts[1].Trim();\n"
                    "        }\n\n"
                    "        for (; i < lines.Length; i++)\n"
                    "        {\n"
                    "            var name = lines[i].Trim();\n"
                    "            if (!lifetime.ContainsKey(name))\n"
                    "            {\n"
                    "                Console.WriteLine(\"?\");\n"
                    "                continue;\n"
                    "            }\n"
                    "            if (lifetime[name] == \"singleton\" && instances.TryGetValue(name, out var id))\n"
                    "            {\n"
                    "                Console.WriteLine(id);\n"
                    "                continue;\n"
                    "            }\n"
                    "            instances[name] = next;\n"
                    "            Console.WriteLine(next);\n"
                    "            next++;\n"
                    "        }\n"
                    "    }\n}\n"
                ),
                "inputs": [
                    "logger=singleton\nrepo=transient\nlogger\nrepo\nrepo\nlogger",
                    "a=transient\na\na\na",
                    "only=singleton\nonly\nunknown\nonly",
                    "x=singleton\ny=singleton\ny\nx",
                ],
            },
            {
                "id": "fw-aspnet-2",
                "title": "Route constraints",
                "description": (
                    "A route only matches when its constraint accepts the segment. Read a route "
                    "with one parameter, its constraint (int, alpha or any) and a path. Print match "
                    "when the path fits the route and the segment satisfies the constraint, "
                    "otherwise print 404."
                ),
                "xpReward": 35,
                "hints": [
                    "Cut the prefix and the suffix, then test only what is left.",
                    "'any' accepts anything without a slash, including digits.",
                ],
                "starterCode": (
                    "using System;\nusing System.Text.RegularExpressions;\n\n"
                    "class Program\n{\n    static void Main()\n    {\n"
                    "        // le rota, restricao e caminho; imprime match ou 404\n"
                    "    }\n}\n"
                ),
                "referenceSolution": (
                    "using System;\nusing System.Text.RegularExpressions;\n\n"
                    "class Program\n{\n"
                    "    static void Main()\n    {\n"
                    "        var lines = Console.In.ReadToEnd().Replace(\"\\r\", \"\")\n"
                    "            .Split('\\n', StringSplitOptions.RemoveEmptyEntries);\n"
                    "        var route = lines[0].Trim();\n"
                    "        var constraint = lines[1].Trim();\n"
                    "        var path = lines[2].Trim();\n\n"
                    "        var m = Regex.Match(route, @\"^(.*)\\{(\\w+)\\}(.*)$\");\n"
                    "        var prefix = m.Groups[1].Value;\n"
                    "        var suffix = m.Groups[3].Value;\n\n"
                    "        if (!path.StartsWith(prefix) || !path.EndsWith(suffix))\n"
                    "        {\n"
                    "            Console.WriteLine(\"404\");\n"
                    "            return;\n"
                    "        }\n\n"
                    "        var raw = path.Substring(prefix.Length, path.Length - prefix.Length - suffix.Length);\n"
                    "        bool ok = constraint switch\n"
                    "        {\n"
                    "            \"int\" => int.TryParse(raw, out _),\n"
                    "            \"alpha\" => raw.Length > 0 && Array.TrueForAll(raw.ToCharArray(), char.IsLetter),\n"
                    "            _ => raw.Length > 0 && !raw.Contains('/')\n"
                    "        };\n\n"
                    "        Console.WriteLine(ok ? \"match\" : \"404\");\n"
                    "    }\n}\n"
                ),
                "inputs": [
                    "/orders/{id}\nint\n/orders/42",
                    "/orders/{id}\nint\n/orders/abc",
                    "/tags/{name}\nalpha\n/tags/rust",
                    "/files/{name}\nany\n/files/a/b",
                ],
            },
        ],
    },
    {
        "frameworkId": "spring",
        "language": "java",
        "problems": [
            {
                "id": "fw-spring-1",
                "title": "Constructor injection",
                "description": (
                    "A container builds a bean by building its dependencies first. Read lines "
                    "'bean=dep1,dep2' and then the bean to create. Print the creation order, one "
                    "bean per line, dependencies before the bean that needs them. Print error when "
                    "a dependency is unknown or the graph has a cycle."
                ),
                "xpReward": 45,
                "hints": [
                    "Resolve depth-first and add a bean to the order only after its dependencies.",
                    "Keep a 'visiting' set to detect a cycle instead of recursing forever.",
                ],
                "starterCode": (
                    "import java.util.*;\n\npublic class Main {\n"
                    "    public static void main(String[] args) {\n"
                    "        // le o grafo de beans e imprime a ordem de criacao\n"
                    "    }\n}\n"
                ),
                "referenceSolution": (
                    "import java.util.*;\n\n"
                    "public class Main {\n"
                    "    static Map<String, List<String>> deps = new LinkedHashMap<>();\n"
                    "    static List<String> order = new ArrayList<>();\n"
                    "    static Set<String> visiting = new HashSet<>();\n\n"
                    "    static boolean resolve(String name) {\n"
                    "        if (order.contains(name)) return true;\n"
                    "        if (!deps.containsKey(name)) return false;\n"
                    "        if (!visiting.add(name)) return false;\n"
                    "        for (String d : deps.get(name)) {\n"
                    "            if (!resolve(d)) return false;\n"
                    "        }\n"
                    "        visiting.remove(name);\n"
                    "        order.add(name);\n"
                    "        return true;\n"
                    "    }\n\n"
                    "    public static void main(String[] args) {\n"
                    "        Scanner sc = new Scanner(System.in);\n"
                    "        String target = null;\n"
                    "        while (sc.hasNextLine()) {\n"
                    "            String line = sc.nextLine().trim();\n"
                    "            if (line.isEmpty()) continue;\n"
                    "            if (!line.contains(\"=\")) { target = line; continue; }\n"
                    "            String[] parts = line.split(\"=\", 2);\n"
                    "            List<String> list = new ArrayList<>();\n"
                    "            if (!parts[1].isBlank()) {\n"
                    "                for (String d : parts[1].split(\",\")) list.add(d.trim());\n"
                    "            }\n"
                    "            deps.put(parts[0].trim(), list);\n"
                    "        }\n"
                    "        if (target == null || !resolve(target)) {\n"
                    "            System.out.println(\"error\");\n"
                    "            return;\n"
                    "        }\n"
                    "        for (String n : order) System.out.println(n);\n"
                    "    }\n}\n"
                ),
                "inputs": [
                    "service=repository\nrepository=connection\nconnection=\nservice",
                    "a=b\nb=a\na",
                    "handler=repo\nrepo=missing\nhandler",
                    "solo=\nsolo",
                ],
            },
            {
                "id": "fw-spring-2",
                "title": "Component scan",
                "description": (
                    "Component scanning registers every class annotated with a stereotype. Read "
                    "lines 'ClassName=annotation' (Component, Service, Repository or Controller) and "
                    "then the annotation to look for. Print the bean names of that stereotype in "
                    "declaration order, separated by spaces, or none."
                ),
                "xpReward": 35,
                "hints": [
                    "The query is the last line without '='.",
                    "Keep the declaration order - the scan finds classes in the order they appear.",
                ],
                "starterCode": (
                    "import java.util.*;\n\npublic class Main {\n"
                    "    public static void main(String[] args) {\n"
                    "        // le as classes e a anotacao procurada e imprime os beans\n"
                    "    }\n}\n"
                ),
                "referenceSolution": (
                    "import java.util.*;\n\n"
                    "public class Main {\n"
                    "    public static void main(String[] args) {\n"
                    "        Scanner sc = new Scanner(System.in);\n"
                    "        List<String[]> beans = new ArrayList<>();\n"
                    "        String query = null;\n"
                    "        while (sc.hasNextLine()) {\n"
                    "            String line = sc.nextLine().trim();\n"
                    "            if (line.isEmpty()) continue;\n"
                    "            if (!line.contains(\"=\")) { query = line; continue; }\n"
                    "            String[] parts = line.split(\"=\", 2);\n"
                    "            beans.add(new String[] { parts[0].trim(), parts[1].trim() });\n"
                    "        }\n"
                    "        StringBuilder sb = new StringBuilder();\n"
                    "        for (String[] b : beans) {\n"
                    "            if (b[1].equals(query)) sb.append(b[0]).append(' ');\n"
                    "        }\n"
                    "        System.out.println(sb.length() == 0 ? \"none\" : sb.toString().trim());\n"
                    "    }\n}\n"
                ),
                "inputs": [
                    "UserService=Service\nUserRepository=Repository\nMailService=Service\nService",
                    "HomeController=Controller\nUserService=Service\nComponent",
                    "A=Component\nB=Component\nC=Component\nComponent",
                    "Only=Repository\nService",
                ],
            },
        ],
    },
    {
        "frameworkId": "axum",
        "language": "rust",
        "problems": [
            {
                "id": "fw-axum-1",
                "title": "Router",
                "description": (
                    "A router matches the method and the path. Read route lines 'METHOD /path=handler' "
                    "and then a request line 'METHOD /path'. Print the handler of the first matching "
                    "route, or 404. Paths match exactly."
                ),
                "xpReward": 40,
                "hints": [
                    "Split a route line on the first '=' - the left side is the method and the path.",
                    "The request is the last line without '='.",
                ],
                "starterCode": (
                    "use std::io::{self, BufRead};\n\nfn main() {\n"
                    "    // le as rotas e o pedido e imprime o handler ou 404\n}\n"
                ),
                "referenceSolution": (
                    "use std::io::{self, BufRead};\n\n"
                    "fn main() {\n"
                    "    let lines: Vec<String> = io::stdin().lock().lines().map(|l| l.unwrap()).collect();\n"
                    "    let mut routes: Vec<(String, String, String)> = Vec::new();\n"
                    "    let mut request = String::new();\n\n"
                    "    for raw in lines {\n"
                    "        let line = raw.trim().to_string();\n"
                    "        if line.is_empty() { continue; }\n"
                    "        if let Some((left, handler)) = line.split_once('=') {\n"
                    "            let parts: Vec<&str> = left.split_whitespace().collect();\n"
                    "            if parts.len() == 2 {\n"
                    "                routes.push((parts[0].to_string(), parts[1].to_string(), handler.trim().to_string()));\n"
                    "            }\n"
                    "        } else {\n"
                    "            request = line;\n"
                    "        }\n"
                    "    }\n\n"
                    "    let req: Vec<&str> = request.split_whitespace().collect();\n"
                    "    if req.len() < 2 { println!(\"404\"); return; }\n\n"
                    "    for (method, path, handler) in &routes {\n"
                    "        if method == req[0] && path == req[1] {\n"
                    "            println!(\"{}\", handler);\n"
                    "            return;\n"
                    "        }\n"
                    "    }\n"
                    "    println!(\"404\");\n}\n"
                ),
                "inputs": [
                    "GET /users=list_users\nPOST /users=create_user\nGET /users",
                    "GET /health=health\nPOST /health=write_health\nPOST /health",
                    "GET /a=first\nGET /a=second\nGET /a",
                    "GET /x=handler\nGET /y",
                ],
            },
            {
                "id": "fw-axum-2",
                "title": "Path extractor",
                "description": (
                    "The Path extractor deserialises the captured segments. Read a route such as "
                    "/users/{id}/posts/{slug} and a path. Print the captured parameters as "
                    "name=value pairs separated by spaces when the path has the same shape, or 400 "
                    "when it does not."
                ),
                "xpReward": 40,
                "hints": [
                    "Compare segment by segment: a literal must be equal, a {name} captures anything.",
                    "An empty captured segment is not a valid parameter - answer 400.",
                ],
                "starterCode": (
                    "use std::io::{self, BufRead};\n\nfn main() {\n"
                    "    // le a rota e o caminho e imprime os parametros ou 400\n}\n"
                ),
                "referenceSolution": (
                    "use std::io::{self, BufRead};\n\n"
                    "fn main() {\n"
                    "    let lines: Vec<String> = io::stdin().lock().lines().map(|l| l.unwrap()).collect();\n"
                    "    let route = lines[0].trim();\n"
                    "    let path = lines[1].trim();\n\n"
                    "    let route_parts: Vec<&str> = route.trim_matches('/').split('/').collect();\n"
                    "    let path_parts: Vec<&str> = path.trim_matches('/').split('/').collect();\n\n"
                    "    if route_parts.len() != path_parts.len() { println!(\"400\"); return; }\n\n"
                    "    let mut out: Vec<String> = Vec::new();\n"
                    "    for (r, p) in route_parts.iter().zip(path_parts.iter()) {\n"
                    "        if r.starts_with('{') && r.ends_with('}') {\n"
                    "            let name = &r[1..r.len() - 1];\n"
                    "            if p.is_empty() { println!(\"400\"); return; }\n"
                    "            out.push(format!(\"{}={}\", name, p));\n"
                    "        } else if r != p {\n"
                    "            println!(\"400\");\n"
                    "            return;\n"
                    "        }\n"
                    "    }\n"
                    "    println!(\"{}\", out.join(\" \"));\n}\n"
                ),
                "inputs": [
                    "/users/{id}/posts/{slug}\n/users/42/posts/hello",
                    "/users/{id}\n/users/42/extra",
                    "/files/{name}\n/files/",
                    "/a/{x}/b\n/a/1/b",
                ],
            },
        ],
    },
]


# NOTA de newlines (regressao do conteudo PHP): em Windows o modo de texto do
# subprocess traduzia o LF do stdin do filho e o CR de volta para LF na leitura,
# injectando newlines espurios no meio das saidas esperadas. Por isso o run_php
# escreve o stdin em bytes, como o LocalCodeRunner da app (o judge da app tambem
# compara por linhas normalizadas). Os outros runners mantem o modo de texto: as
# suas solucoes toleram CR (trim/strip) e a leitura normaliza, pelo que as saidas
# continuam com LF como sempre.


def run_python(code: str, stdin: str) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "main.py"
        path.write_text(code, encoding="utf-8")
        proc = subprocess.run([__import__("sys").executable, str(path)],
                              input=stdin, capture_output=True, text=True, timeout=20, encoding="utf-8")
    if proc.returncode != 0:
        raise SystemExit(f"python falhou:\n{proc.stderr}")
    return proc.stdout


def run_java(code: str, stdin: str) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "Main.java"
        path.write_text(code, encoding="utf-8")
        build = subprocess.run(["javac", str(path)], capture_output=True, text=True, timeout=120)
        if build.returncode != 0:
            raise SystemExit(f"javac falhou:\n{build.stderr}")
        proc = subprocess.run(["java", "-cp", tmp, "Main"], input=stdin,
                              capture_output=True, text=True, timeout=20, encoding="utf-8")
    if proc.returncode != 0:
        raise SystemExit(f"java falhou:\n{proc.stderr}")
    return proc.stdout


def run_csharp(code: str, stdin: str) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "Program.cs").write_text(code, encoding="utf-8")
        (Path(tmp) / "App.csproj").write_text(CS_PROJ, encoding="utf-8")
        build = subprocess.run(["dotnet", "build", str(Path(tmp) / "App.csproj"), "-c", "Debug", "--nologo", "-v", "q"],
                               capture_output=True, text=True, timeout=300, cwd=tmp)
        if build.returncode != 0:
            raise SystemExit(f"dotnet falhou:\n{build.stdout}\n{build.stderr}")
        dll = Path(tmp) / "bin" / "Debug" / "net8.0" / "App.dll"
        proc = subprocess.run(["dotnet", "exec", str(dll)], input=stdin,
                              capture_output=True, text=True, timeout=20, encoding="utf-8")
    if proc.returncode != 0:
        raise SystemExit(f"csharp falhou:\n{proc.stderr}")
    return proc.stdout


def run_rust(code: str, stdin: str) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "main.rs"
        src.write_text(code, encoding="utf-8")
        exe = Path(tmp) / "main.exe"
        build = subprocess.run(["rustc", "--edition", "2021", "-O", str(src), "-o", str(exe)],
                              capture_output=True, text=True, timeout=300)
        if build.returncode != 0:
            raise SystemExit(f"rustc falhou:\n{build.stderr}")
        proc = subprocess.run([str(exe)], input=stdin, capture_output=True, text=True, timeout=20, encoding="utf-8")
    if proc.returncode != 0:
        raise SystemExit(f"rust falhou:\n{proc.stderr}")
    return proc.stdout


def run_php(code: str, stdin: str) -> str:
    import shutil
    php = shutil.which("php") or shutil.which("php.exe")
    if not php:
        root = Path.home() / "AppData" / "Local" / "Microsoft" / "WinGet" / "Packages"
        if root.exists():
            for p in root.glob("PHP.PHP.*/php.exe"):
                php = str(p)
                break
    if not php:
        raise SystemExit("php nao encontrado")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "main.php"
        path.write_text(code, encoding="utf-8")
        # stdin em bytes (sem traducao de newlines) e stdout limpo: os warnings
        # do PHP iriam para o stdout e nunca deixariam o caso reproduzivel,
        # ainda por cima com o caminho temporario dentro da mensagem.
        proc = subprocess.run([php, "-d", "display_errors=0", "-d", "error_reporting=0",
                                str(path)], input=stdin.encode("utf-8"),
                              capture_output=True, timeout=20)
    if proc.returncode != 0:
        raise SystemExit(f"php falhou:\n{proc.stderr.decode('utf-8', 'replace')}")
    return proc.stdout.decode("utf-8")


RUNNERS = {
    "python": run_python,
    "java": run_java,
    "csharp": run_csharp,
    "rust": run_rust,
    "php": run_php,
}


def main() -> None:
    tracks = []
    for track in TRACKS:
        runner = RUNNERS[track["language"]]
        problems = []
        for problem in track["problems"]:
            cases = []
            for stdin in problem["inputs"]:
                expected = runner(problem["referenceSolution"], stdin)
                cases.append({"input": stdin, "expectedOutput": expected})
            problems.append({
                "id": problem["id"],
                "title": problem["title"],
                "description": problem["description"],
                "starterCode": problem["starterCode"],
                "xpReward": problem["xpReward"],
                "testCases": cases,
                "hints": problem["hints"],
                "referenceSolution": problem["referenceSolution"],
            })
            print(f"  {problem['id']:<14} {len(cases)} casos")
        tracks.append({
            "frameworkId": track["frameworkId"],
            "language": track["language"],
            "problems": problems,
        })

    OUT.write_text(json.dumps({"tracks": tracks}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    total = sum(len(p["testCases"]) for t in tracks for p in t["problems"])
    print(f"escrito {OUT.name}: {len(tracks)} tracks, "
          f"{sum(len(t['problems']) for t in tracks)} problemas, {total} casos de teste")


if __name__ == "__main__":
    main()
