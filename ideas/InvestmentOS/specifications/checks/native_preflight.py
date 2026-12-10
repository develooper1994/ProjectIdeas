"""D0-A read-only host preflight. No install, network download, or approval."""
import importlib.util
import json
import platform
import shutil
import sqlite3
import subprocess
import sys


def probe(argv, seconds=8):
    if not shutil.which(argv[0]):
        return {'status': 'missing'}
    try:
        r = subprocess.run(argv, capture_output=True, text=True, timeout=seconds)
        return {'status': 'ok' if r.returncode == 0 else 'failed',
                'exit': r.returncode, 'output': r.stdout.strip()[:2048]}
    except subprocess.TimeoutExpired:
        return {'status': 'timeout'}
    except OSError as e:
        return {'status': 'failed', 'errno': e.errno}


def main():
    rust = probe(['rustc', '-Vv'])
    cargo = probe(['cargo', '--version'])
    dns = {h: probe(['getent', 'ahosts', h])['status'] for h in
           ('static.rust-lang.org', 'index.crates.io', 'github.com')}
    db = sqlite3.connect(':memory:')
    version, source = db.execute('SELECT sqlite_version(), sqlite_source_id()').fetchone()
    db.close()
    blockers = []
    if rust['status'] != 'ok' or cargo['status'] != 'ok':
        blockers.append('RUST_TOOLCHAIN_UNAVAILABLE')
    elif 'release: 1.100.1' not in rust['output'].splitlines():
        blockers.append('RUST_VERSION_NOT_DEP_001_CANDIDATE')
    report = {'schema_version': '1.0.0', 'kind': 'native_pilot_preflight',
              'status': 'BLOCKED' if blockers else 'PREFLIGHT_ONLY',
              'host': {'system': platform.system(), 'machine': platform.machine(),
                       'release': platform.freedesktop_os_release().get('PRETTY_NAME', 'unknown') if sys.platform.startswith('linux') else platform.system()},
              'rustc': rust, 'cargo': cargo, 'dns_resolution': dns,
              'python_reference': {'version': platform.python_version(), 'sqlite': version,
                                   'sqlite_source_id': source,
                                   'duckdb': importlib.util.find_spec('duckdb') is not None,
                                   'pyarrow': importlib.util.find_spec('pyarrow') is not None},
              'blockers': blockers,
              'note': 'DNS failure does not rule out an approved offline cache. Python SQLite is not linked Rust engine evidence. Exit 0 only permits attempting the pilot, never design approval.'}
    print(json.dumps(report, indent=2))
    return 2 if blockers else 0


if __name__ == '__main__':
    sys.exit(main())
