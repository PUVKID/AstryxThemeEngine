"""실제 Rust 실행 파일의 인터페이스·팔레트 보존·실패 처리를 검사합니다."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXE = ROOT / 'target/release/astryx-theme.exe'

def call(*args):
    return subprocess.run([str(EXE), *args], capture_output=True, encoding='utf-8', timeout=5)

for mode in ('light', 'dark'):
    result = call('--format', 'json', '--mode', mode, '--accent', '#00FF44')
    assert result.returncode == 0, result.stderr
    palette = json.loads(result.stdout)
    assert palette['colors']['accent'] == '#00FF44'
    assert palette['mode'] == mode
    assert palette['control_height'] == 44
    for fmt, fragment in [('css', '--color-primary: #00FF44'), ('qss', 'QPushButton:focus'), ('android', '<color name="astryx_accent">#00FF44</color>')]:
        result = call('--format', fmt, '--mode', mode, '--accent', '#00FF44')
        assert result.returncode == 0 and fragment in result.stdout, (fmt, result.stderr)
        assert '\ufffd' not in result.stdout
for args in [[], ['--format', 'css'], ['--format','css','--mode','light','--accent','#fff;url(x)'],
             ['--format','css','--mode','light','--mode','dark'], ['--format','css','--mode','automatic']]:
    result = call(*args)
    assert result.returncode == 2 and not result.stdout and '테마 생성 실패' in result.stderr
print('PASS: 실제 Rust CLI 8개 정상 출력·5개 실패 입력, 팔레트 보존·UTF-8 확인')
