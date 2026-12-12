#!/usr/bin/env bash
# Reproduction driver. Use a disposable pilot root and pre-provisioned Cargo home.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
cd "$1"
: "${CARGO_HOME:?set the isolated Cargo home}"
export CARGO_TARGET_DIR="$PWD/np08/target" CARGO_NET_OFFLINE=true
test ! -e "$CARGO_TARGET_DIR"
mkdir -p np08
python "$here/cache.py" "$CARGO_HOME"/registry/cache/index.crates.io-*
python - "$here/../np07-candidate/inventory.json" <<'PY'
import hashlib,json,pathlib,sys
records=json.load(open(sys.argv[1]))['pilots']
for name,record in records.items():
    for path,digest in record['sha256'].items():
        raw=(pathlib.Path('.pilot')/name/path).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=digest:
            raise ValueError(name+' '+path)
PY
python "$here/inputs.py" np08/run > np08/inputs.json
cmp "$here/inputs.json" np08/inputs.json
for d in np04 np04-logical np03-stress np05; do
    for op in build test; do
        python "$here/../np07-candidate/run_isolated.py" cargo "$op" \
            --manifest-path ".pilot/$d/Cargo.toml" --locked --offline -j2 \
            >"np08/$d.$op" 2>"np08/$d.$op.log" || {
                tail -10 "np08/$d.$op.log"
                exit 1
            }
    done
done
python "$here/exercise.py" "$PWD" > np08/results.json
