<?php
function compile_pattern($p) {
    $parts = [];
    $names = [];
    $i = 0;
    $len = strlen($p);
    while ($i < $len) {
        if ($p[$i] === '<') {
            $j = strpos($p, '>', $i);
            list($conv, $name) = explode(':', substr($p, $i + 1, $j - $i - 1));
            $names[] = [$name, $conv];
            // '/' delimitador da regex tambem escapa dentro da classe de caracteres,
            // senao o PHP ve ']' como modificador e emite "Unknown modifier ']'".
            $parts[] = ($conv === 'int') ? '(\d+)' : '([^\/]+)';
            $i = $j + 1;
        } else {
            $j = strpos($p, '<', $i);
            if ($j === false) $j = $len;
            $parts[] = preg_quote(substr($p, $i, $j - $i), '/');
            $i = $j;
        }
    }
    return ['/^' . implode('', $parts) . '$/', $names];
}

$raw = file_get_contents('php://stdin');
$lines = explode("\n", $raw);
$n = (int) trim($lines[0]);
$raw_patterns = array_slice($lines, 1, $n);
$path = trim($lines[1 + $n]);

$compiled = [];
foreach ($raw_patterns as $p) {
    $compiled[] = compile_pattern($p);
}

$matched = false;
foreach (array_values($raw_patterns) as $idx => $raw) {
    list($rx, $names) = $compiled[$idx];
    if (preg_match($rx, $path, $m)) {
        $out = [$raw];
        foreach ($names as $k => $pair) {
            list($name, $conv) = $pair;
            $value = $m[$k + 1];
            $out[] = $name . '=' . ($conv === 'int' ? (int) $value : $value);
        }
        echo implode(' ', $out) . "\n";
        $matched = true;
        break;
    }
}
if (!$matched) echo "404\n";
