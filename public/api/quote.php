<?php
/**
 * Stellar Packaging Solutions - quote request handler (PHP 7.4+ / 8.x, shared hosting friendly).
 * Receives the multipart form from /contact, validates it again on the server and
 * emails it to the sales mailbox with the optional artwork attached.
 * Replies with JSON: {"ok":true,"reference":"..."} or {"ok":false,"error":"..."}.
 *
 * Configure the three constants below, then upload the /api folder with the site.
 */
const TO_EMAIL   = 'sales@stellarpackagingsolutions.com';
const FROM_EMAIL = 'no-reply@stellarpackagingsolutions.com'; // must be a mailbox on your own domain (SPF/DKIM)
const MAX_FILE_MB = 10;

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function out(int $code, array $body): void { http_response_code($code); echo json_encode($body, JSON_UNESCAPED_UNICODE); exit; }
function clean(string $v, int $max = 2000): string { $v = trim(str_replace(["\r", "\0"], '', $v)); return mb_substr($v, 0, $max); }
function header_safe(string $v): string { return trim(preg_replace('/[\r\n]+/', ' ', $v)); }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(405, ['ok' => false, 'error' => 'method']);
if (!empty($_POST['website'])) out(200, ['ok' => true, 'reference' => 'ok']);          // honeypot: pretend success to bots

$d = [];
foreach (['name', 'company', 'email', 'phone', 'category', 'quantity', 'requirements', 'message', 'industry', 'lang'] as $k) {
    $d[$k] = clean((string)($_POST[$k] ?? ''), in_array($k, ['requirements', 'message'], true) ? 4000 : 300);
}
$digits = preg_replace('/\D/', '', $d['phone']);
$errors = [];
if (mb_strlen($d['name']) < 2) $errors[] = 'name';
if (mb_strlen($d['company']) < 2) $errors[] = 'company';
if (!filter_var($d['email'], FILTER_VALIDATE_EMAIL)) $errors[] = 'email';
if (strlen($digits) < 8 || strlen($digits) > 15) $errors[] = 'phone';
if ($d['category'] === '') $errors[] = 'category';
if (mb_strlen($d['requirements']) < 10) $errors[] = 'requirements';

$file = $_FILES['artwork'] ?? null;
$hasFile = $file && $file['error'] === UPLOAD_ERR_OK;
if ($file && $file['error'] !== UPLOAD_ERR_OK && $file['error'] !== UPLOAD_ERR_NO_FILE) $errors[] = 'artwork';
if ($hasFile) {
    $ext = strtolower(pathinfo($file['name'], PATHINFO_EXTENSION));
    if (!in_array($ext, ['pdf', 'ai', 'eps', 'psd', 'png', 'jpg', 'jpeg', 'zip'], true) || $file['size'] > MAX_FILE_MB * 1048576) $errors[] = 'artwork';
}
if ($errors) out(422, ['ok' => false, 'error' => 'invalid: ' . implode(',', $errors)]);

$ref = 'SPS-' . date('ymd') . '-' . strtoupper(substr(bin2hex(random_bytes(3)), 0, 5));
$subject = header_safe("Quote request $ref - {$d['company']} ({$d['category']})");
$text = "Reference: $ref\nLanguage: {$d['lang']}\n\nName: {$d['name']}\nCompany: {$d['company']}\nEmail: {$d['email']}\nPhone / WhatsApp: {$d['phone']}\n"
      . "Product category: {$d['category']}\nEstimated quantity: {$d['quantity']}\n"
      . ($d['industry'] !== '' ? "Context: {$d['industry']}\n" : '')
      . "\nPackaging requirements:\n{$d['requirements']}\n\nAdditional message:\n{$d['message']}\n";

$boundary = 'b' . bin2hex(random_bytes(8));
$headers = "From: Stellar Website <" . FROM_EMAIL . ">\r\nReply-To: " . header_safe($d['name']) . " <" . $d['email'] . ">\r\nMIME-Version: 1.0\r\n";
if ($hasFile) {
    $headers .= "Content-Type: multipart/mixed; boundary=\"$boundary\"\r\n";
    $body = "--$boundary\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n\r\n$text\r\n"
          . "--$boundary\r\nContent-Type: application/octet-stream; name=\"" . header_safe(basename($file['name'])) . "\"\r\n"
          . "Content-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"" . header_safe(basename($file['name'])) . "\"\r\n\r\n"
          . chunk_split(base64_encode(file_get_contents($file['tmp_name']))) . "--$boundary--";
} else {
    $headers .= "Content-Type: text/plain; charset=UTF-8\r\n";
    $body = $text;
}
$sent = mail(TO_EMAIL, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $headers);
if (!$sent) out(500, ['ok' => false, 'error' => 'mail']);
out(200, ['ok' => true, 'reference' => $ref]);
