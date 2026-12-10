<?php
$raw = file_get_contents('php://stdin');
$lines = explode("\n", $raw);
$ruleLines = [];
$valueLines = [];
$inValues = false;
foreach ($lines as $line) {
    $t = trim($line);
    if ($t === '') continue;
    if (strpos($t, '=') === false) { $inValues = true; continue; }
    if ($inValues) $valueLines[] = $t; else $ruleLines[] = $t;
}
$rules = [];
foreach ($ruleLines as $l) { list($f,$t)=explode('=',$l,2); $rules[trim($f)]=trim($t); }
$values = [];
foreach ($valueLines as $l) { list($f,$v)=explode('=',$l,2); $values[trim($f)]=$v; }

foreach (array_keys($rules) as $field) {
    $type = $rules[$field];
    $val = array_key_exists($field, $values) ? $values[$field] : '';
    $ok = true;
    if ($type === 'required') {
        if (trim($val) === '') $ok = false;
    } elseif ($type === 'int') {
        if (!preg_match('/^-?\d+$/', trim($val))) $ok = false;
    } elseif ($type === 'alpha') {
        if (!preg_match('/^[A-Za-z]+$/', trim($val))) $ok = false;
    }
    if (!$ok) { echo "invalid: " . $field . "\n"; return; }
}
echo "valid\n";
