param([Parameter(Mandatory=$true)][string]$MathlibProject, [switch]$Fresh)
$ErrorActionPreference = 'Stop'
$here = $PSScriptRoot
$packages = Join-Path $MathlibProject '.lake/packages'
$mathlib = Join-Path $packages 'mathlib'
$pin = (git -C $mathlib rev-parse HEAD).Trim()
if ($LASTEXITCODE -ne 0 -or $pin -ne '065356127b1dc0016f66b7283ce0ce2c4055aa55') {
    throw 'Mathlib source pin mismatch'
}
$pins = Get-Content -Raw (Join-Path $here 'dependency-pins.json') | ConvertFrom-Json
foreach ($row in $pins.packages) {
    $pkg = Join-Path $packages $row.package
    $actual = (git -C $pkg rev-parse HEAD).Trim()
    if ($LASTEXITCODE -ne 0 -or $actual -ne $row.revision) {
        throw "Dependency pin mismatch: $($row.package)"
    }
    if (@(git -C $pkg status --porcelain --untracked-files=no).Count -ne 0) {
        throw "Tracked dependency changes: $($row.package)"
    }
}
$env:LEAN_PATH = "$here;" + ((Get-ChildItem $packages -Directory | ForEach-Object {
    Join-Path $_.FullName '.lake/build/lib/lean'
} | Where-Object { Test-Path $_ }) -join ';')
$toolchain = 'leanprover/lean4:v4.35.0-rc2'
Push-Location $here
try {
    lean +$toolchain --version
    if ($LASTEXITCODE -ne 0) { throw 'Unable to resolve toolchain' }
    foreach ($module in @('Bridge','LogDecay','Progression')) {
        lean +$toolchain -o "$module.olean" "$module.lean"
        if ($LASTEXITCODE -ne 0) { throw "Module failed: $module" }
    }
    if ($Fresh) {
        $leanexe = (elan which lean).Trim()
        if ($LASTEXITCODE -ne 0) { throw 'Unable to resolve pinned checker' }
        $checker = Join-Path (Split-Path $leanexe) 'leanchecker.exe'
        & $checker --fresh Progression
        if ($LASTEXITCODE -ne 0) { throw 'Fresh recursive verification failed' }
    }
} finally { Pop-Location }
