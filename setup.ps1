# setup.ps1 - Use existing .venv or create gno-venv

# Install ffmpeg via winget if missing
if (!(Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    winget install -e --id Gyan.FFmpeg --accept-package-agreements --accept-source-agreements
    $env:Path = [System.Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [System.Environment]::GetEnvironmentVariable('Path', 'User')
}

# venv location
$venvPath = Join-Path $PSScriptRoot ".venv"
if (!(Test-Path $venvPath)) {
    $venvPath = Join-Path $PSScriptRoot "gno-venv"
    if (!(Test-Path $venvPath)) {
        Write-Host "No .venv found — creating gno-venv..." -ForegroundColor Cyan
        python -m venv $venvPath
    }
}

# Install yt-dlp into the venv
$pyExe = Join-Path $venvPath "Scripts\python.exe"
if (!(Test-Path $pyExe)) {
    Write-Error "Python executable not found in $venvPath"
    exit 1
}
& $pyExe -m pip install --upgrade pip yt-dlp

# Rename ytsh.py to ytdl.py if needed
Rename-Item "$PSScriptRoot\ytsh.py" "$PSScriptRoot\ytdl.py" -ErrorAction SilentlyContinue

# Add ytdl function to PowerShell profile
$profilePath = $PROFILE.CurrentUserAllHosts
if (!(Test-Path $profilePath)) { New-Item -Path $profilePath -ItemType File -Force }

$funcDef = @"
function ytdl {
    param([Parameter(ValueFromRemainingArguments=`$true)] `$Args)
    `$py = '$pyExe'
    `$script = '$PSScriptRoot\ytdl.py'
    if (-not (Test-Path `$script)) { Write-Error "ytdl.py not found at `$script"; return }
    & `$py `$script @Args
}
"@

$existingContent = Get-Content $profilePath -Raw
if ($existingContent -notmatch [regex]::Escape("function ytdl {")) {
    Add-Content -Path $profilePath -Value "`n$funcDef"
}

Write-Host "Setup complete. Restart PowerShell or run '. $profilePath'. Then type 'ytdl' to run."

