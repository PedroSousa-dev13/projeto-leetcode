<?php
$raw = file_get_contents('php://stdin');
$lines = explode("\n", $raw);
$deps = [];
$target = null;
foreach ($lines as $line) {
    $line = trim($line);
    if ($line === '') continue;
    if (strpos($line, '=') === false) { $target = $line; continue; }
    list($name, $rest) = explode('=', $line, 2);
    $list = [];
    if (trim($rest) !== '') {
        foreach (explode(',', $rest) as $d) {
            $d = trim($d);
            if ($d !== '') $list[] = $d;
        }
    }
    $deps[trim($name)] = $list;
}

$order = [];
$visiting = [];
$ok = true;
function resolve($name, &$deps, &$order, &$visiting, &$ok) {
    if (in_array($name, $order)) return;
    if (!array_key_exists($name, $deps)) { $ok = false; return; }
    if (in_array($name, $visiting)) { $ok = false; return; }
    $visiting[] = $name;
    foreach ($deps[$name] as $d) {
        resolve($d, $deps, $order, $visiting, $ok);
        if (!$ok) return;
    }
    $visiting = array_values(array_diff($visiting, [$name]));
    $order[] = $name;
}

if ($target !== null) {
    resolve($target, $deps, $order, $visiting, $ok);
}
if (!$ok || $target === null) {
    echo "error\n";
} else {
    foreach ($order as $n) echo $n . "\n";
}
