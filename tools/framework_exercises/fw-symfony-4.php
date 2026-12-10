<?php
$raw = file_get_contents('php://stdin');
$lines = explode("\n", $raw);
$listeners = [];
$event = null;
foreach ($lines as $line) {
    $t = trim($line);
    if ($t === '') continue;
    if (strpos($t, '=') === false) { $event = $t; continue; }
    list($name, $pri) = explode('=', $t, 2);
    $listeners[] = [trim($name), (int) trim($pri)];
}
// sort by priority desc, then declaration order
usort($listeners, function ($a, $b) {
    if ($a[1] !== $b[1]) return $b[1] <=> $a[1];
    return 0; // stable not guaranteed; keep insertion via index
});
// stable sort by priority desc preserving declaration order for ties
$indexed = [];
foreach ($listeners as $i => $l) $indexed[] = [$i, $l[0], $l[1]];
usort($indexed, function ($a, $b) {
    if ($a[2] !== $b[2]) return $b[2] <=> $a[2];
    return $a[0] <=> $b[0];
});
$names = array_map(function ($x) { return $x[1]; }, $indexed);
if (count($names) === 0) echo "none\n";
else echo implode(' ', $names) . "\n";
