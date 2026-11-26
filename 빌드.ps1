param([ValidateSet('test','release')][string]$Mode='release')
$ErrorActionPreference='Stop'
# MSVC 및 Windows SDK가 준비된 개발자 PowerShell에서 실행합니다.
Push-Location -LiteralPath $PSScriptRoot
try {
    if($Mode -eq 'test'){ & cargo test --locked }
    else { & cargo build --release --locked }
    if($LASTEXITCODE -ne 0){throw "Rust 빌드 실패: $LASTEXITCODE"}
} finally { Pop-Location }
