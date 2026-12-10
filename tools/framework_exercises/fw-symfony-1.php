<?php
$raw = file_get_contents('php://stdin');
$lines = explode("\n", $raw);
$routes = [];
$request = '';
foreach ($lines as $line) {
    $line = trim($line);
    if ($line === '') continue;
    if (strpos($line, '=') !== false) {
        list($left, $handler) = explode('=', $line, 2);
        $parts = preg_split('/\s+/', trim($left));
        if (count($parts) === 2) {
            $routes[] = [$parts[0], $parts[1], trim($handler)];
        }
    } else {
        $request = $line;
    }
}
$req = preg_split('/\s+/', trim($request));
if (count($req) < 2) { echo "404\n"; return; }
foreach ($routes as $r) {
    if ($r[0] === $req[0] && $r[1] === $req[1]) {
        echo $r[2] . "\n";
        return;
    }
}
echo "404\n";
