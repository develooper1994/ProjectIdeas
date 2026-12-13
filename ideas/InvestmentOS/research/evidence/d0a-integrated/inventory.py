import hashlib, re, sys, tarfile, tomllib, json, collections
lockp, d = sys.argv[1], sys.argv[2]
lock = open(lockp).read()
pk = re.findall(r'\[\[package\]\]\nname = "([^"]+)"\nversion = "([^"]+)"\nsource = "registry[^"]*"\nchecksum = "([0-9a-f]+)"', lock)
rows = []; bad = []
for n, v, ck in pk:
    raw = open(f"{d}/{n}-{v}.crate", "rb").read()
    if hashlib.sha256(raw).hexdigest() != ck: bad.append(n); continue
    import io
    with tarfile.open(fileobj=io.BytesIO(raw)) as t:
        names = t.getnames()
        man = tomllib.loads(t.extractfile(f"{n}-{v}/Cargo.toml").read().decode())
        lic_files = [x for x in names if re.search(r'/(LICEN[SC]E|COPYING|NOTICE)[^/]*$', x, re.I) and x.count('/') == 1]
    p = man.get("package", {})
    native = [x for x in names if x.endswith(('.c', '.cc', '.cpp', '.h', '.hpp', '.S', '.asm'))]
    rows.append(dict(name=n, version=v, license=p.get("license"), license_file=p.get("license-file"),
                     links=p.get("links"), build_rs=f"{n}-{v}/build.rs" in names or bool(p.get("build")),
                     native_files=len(native), top_license_files=len(lic_files)))
print(json.dumps(dict(checksum_mismatch=bad, packages=rows), indent=0))
