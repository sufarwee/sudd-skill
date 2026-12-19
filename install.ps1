# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
$ErrorActionPreference = "Stop"
$RepoUrl = "https://github.com/sufarwee/sudd-skill.git"
$TmpDir = Join-Path $env:TEMP ("sudd-" + [guid]::NewGuid().ToString())

try {
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
        Write-Error "Requires git to clone sudd-skill."
        exit 1
    }
    git clone --depth 1 $RepoUrl $TmpDir | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "Failed to clone $RepoUrl" }
    if (Get-Command node -ErrorAction SilentlyContinue) {
        node "$TmpDir\bin\install.js" $args
    } elseif (Get-Command python -ErrorAction SilentlyContinue) {
        python "$TmpDir\src\sudd_skill\install.py" $args
    } else {
        Write-Error "Requires Node.js or Python."
    }
} finally {
    if (Test-Path $TmpDir) { Remove-Item -Recurse -Force $TmpDir }
}
