param([string]$Destino = "$env:USERPROFILE\.claude\skills", [switch]$SoCopiar)
$ErrorActionPreference = 'Stop'
$origem = Join-Path $PSScriptRoot 'skills'

function Atualiza-Path {
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
}
function Funciona($nome, $arg) {
    if (-not (Get-Command $nome -ErrorAction SilentlyContinue)) { return $false }
    try { $null = & $nome $arg 2>$null; return ($LASTEXITCODE -eq 0) } catch { return $false }
}

Write-Host "`nSkills de YouTube (método do Mago + watch)`n" -ForegroundColor Cyan

if (Test-Path "$Destino\professor-youtube\references\transcricoes") {
    Write-Host 'Este computador já tem a versão original das skills. Não mudei nada.' -ForegroundColor Yellow
    exit 2
}

function Garante($nome, $teste, $id) {
    if (& $teste) { Write-Host "ok     $nome"; return }
    Write-Host "falta  $nome" -ForegroundColor Yellow
    if ((Read-Host "       Instalar agora? (S/N)") -notmatch '^[sS]') { return }
    winget install --id $id -e --accept-source-agreements --accept-package-agreements
    Atualiza-Path
    if (-not (& $teste)) { Write-Host '       Se acabou de instalar, feche esta janela e abra o INSTALAR de novo.' -ForegroundColor Yellow }
}

if (-not $SoCopiar) {
    Garante 'Python' { Funciona 'python' '--version' } 'Python.Python.3.13'
    if (Funciona 'python' '--version') {
        Write-Host 'Instalando os complementos do Python (pode levar uns 2 minutos)...'
        & python -m pip install --disable-pip-version-check -q -U -r (Join-Path $PSScriptRoot 'requirements.txt')
        if ($LASTEXITCODE -ne 0) { Write-Host 'Os complementos do Python não instalaram. Confira a internet e abra o INSTALAR de novo.' -ForegroundColor Red; exit 1 }
    } else {
        Write-Host 'Sem o Python as skills respondem, mas os scripts de busca não rodam.' -ForegroundColor Yellow
    }
    Garante 'yt-dlp (lê o YouTube)' { Funciona 'yt-dlp' '--version' } 'yt-dlp.yt-dlp'
    Garante 'Deno (evita o bloqueio do YouTube)' { Funciona 'deno' '--version' } 'DenoLand.Deno'
    Garante 'ffmpeg (abre vídeos)' { Funciona 'ffmpeg' '-version' } 'Gyan.FFmpeg'
}

New-Item -ItemType Directory -Force -Path $Destino | Out-Null
$n = 0
foreach ($s in Get-ChildItem $origem -Directory) {
    $alvo = Join-Path $Destino $s.Name
    New-Item -ItemType Directory -Force -Path $alvo | Out-Null
    Copy-Item -Path "$($s.FullName)\*" -Destination $alvo -Recurse -Force
    $n++
}
Write-Host "`nPronto: $n skills em $Destino" -ForegroundColor Green
Write-Host 'Abra uma conversa nova no Claude (aba Code) e peça, por exemplo: "acha um nicho de YouTube para mim".'
