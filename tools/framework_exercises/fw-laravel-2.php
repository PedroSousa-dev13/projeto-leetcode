<?php
$raw = file_get_contents('php://stdin');
$lines = explode("\n", $raw);
$template = $lines[0];
$ctx = [];
for ($i = 1; $i < count($lines); $i++) {
    if (strpos($lines[$i], '=') !== false) {
        list($key, $value) = explode('=', $lines[$i], 2);
        $ctx[trim($key)] = $value;
    }
}
echo preg_replace_callback('/\{\{\s*(\w+)\s*\}\}/', function ($m) use ($ctx) {
    return array_key_exists($m[1], $ctx) ? $ctx[$m[1]] : $m[0];
}, $template) . "\n";
