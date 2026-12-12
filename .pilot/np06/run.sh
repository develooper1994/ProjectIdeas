#!/usr/bin/env bash
# Disposable GitHub-hosted runner only. No real private data.
set -euo pipefail
umask 077
test "$(id -u)" = 0
test "$GITHUB_ACTIONS" = true
test "$NP06_DISPOSABLE_RUNNER" = yes
owner="$1"
test "$(id -u "$owner")" != 0
for x in cryptsetup losetup findmnt systemd-creds mkfs.ext4 python3 runuser; do command -v "$x" >/dev/null; done
root=$(mktemp -d /tmp/investmentos-np06.XXXXXXXX)
mem=$(mktemp -d /dev/shm/investmentos-np06.XXXXXXXX)
mapper="np06_$(basename "$root" | tr -cd '[:alnum:]')"
loop=""
cleanup(){
  set +e
  mountpoint -q "$root/mounted" && umount "$root/mounted"
  test ! -e "/dev/mapper/$mapper" || cryptsetup close "$mapper"
  test -z "$loop" || losetup -d "$loop"
  rm -rf -- "$root" "$mem"
}
trap cleanup EXIT
mkdir "$root/mounted" "$root/plain" "$root/ipc"
chmod 0711 "$root"
chown "$owner" "$root/ipc"; chmod 0700 "$root/ipc"
head -c 32 /dev/urandom > "$mem/key"
systemd-creds encrypt --with-key=host --name=np06-volume "$mem/key" "$root/credential" >/dev/null
systemd-creds decrypt --name=np06-volume "$root/credential" "$mem/recovered" >/dev/null
cmp -s "$mem/key" "$mem/recovered"
if systemd-creds decrypt --name=np06-wrong "$root/credential" "$mem/wrong" >/dev/null 2>&1; then echo 'wrong credential accepted' >&2; exit 1; fi
python3 - "$root/credential" "$root/tampered" <<'PY'
import base64,pathlib,sys
p,q=map(pathlib.Path,sys.argv[1:])
b=bytearray(base64.b64decode(p.read_bytes()))
b[-1]^=1
q.write_bytes(base64.b64encode(b)+b'\n')
PY
if systemd-creds decrypt --name=np06-volume "$root/tampered" "$mem/tampered" >/dev/null 2>&1; then echo 'tampered credential accepted' >&2; exit 1; fi
echo NP06_HOST_CREDENTIAL_AUTHENTICATION_PASS
# Only format the loop device backed by our unique temporary regular file.
truncate -s 96M "$root/volume.img"
test -f "$root/volume.img" && test ! -L "$root/volume.img"
loop=$(losetup --find --show "$root/volume.img")
test "$(losetup -n -O BACK-FILE "$loop")" = "$root/volume.img"
test ! -e "/dev/mapper/$mapper"
cryptsetup luksFormat --batch-mode --type luks2 --key-file "$mem/recovered" "$loop" >/dev/null
cryptsetup open --type luks2 --key-file "$mem/recovered" "$loop" "$mapper"
test -b "/dev/mapper/$mapper"
mkfs.ext4 -q "/dev/mapper/$mapper"
mount -o nodev,nosuid,noexec "/dev/mapper/$mapper" "$root/mounted"
test "$(findmnt -n -o MAJ:MIN --mountpoint "$root/mounted")" = "$(lsblk -dn -o MAJ:MIN "/dev/mapper/$mapper")"
cryptsetup status "$mapper" | grep -Eq 'type:[[:space:]]+LUKS2'
chown "$owner" "$root/mounted" "$root/plain"; chmod 0700 "$root/mounted" "$root/plain"
export NP06_MOUNT="$root/mounted" NP06_PLAIN="$root/plain" NP06_OWNER_UID="$(id -u "$owner")" NP06_MAPPER="$mapper"
python3 - <<'PY'
import os,stat,subprocess,pathlib
root=pathlib.Path(os.environ['NP06_MOUNT'])
plain=pathlib.Path(os.environ['NP06_PLAIN'])
uid=int(os.environ['NP06_OWNER_UID'])
mapper=os.environ['NP06_MAPPER']
def allow(path, key_available):
    if not key_available or path.is_symlink(): return False
    s=path.stat()
    if not stat.S_ISDIR(s.st_mode) or s.st_uid!=uid or stat.S_IMODE(s.st_mode)!=0o700:return False
    m=subprocess.run(['findmnt','-n','-o','MAJ:MIN','--mountpoint',str(path)],capture_output=True,text=True)
    d=subprocess.check_output(['lsblk','-dn','-o','MAJ:MIN','/dev/mapper/'+mapper],text=True)
    return m.returncode==0 and m.stdout.strip()==d.strip()
assert allow(root,True)
assert not allow(root,False)
assert not allow(plain,True)
assert not (plain/'private.sqlite').exists()
assert not (root/'private.sqlite').exists()
print('NP06_PRIVATE_ADMISSION_NEGATIVE_PASS')
PY
runuser -u "$owner" -- python3 - "$root/mounted" <<'PY'
import os,pathlib,sqlite3,sys
os.umask(0o077)
p=pathlib.Path(sys.argv[1]); c=sqlite3.connect(p/'private.sqlite')
assert c.execute('PRAGMA journal_mode=WAL').fetchone()[0]=='wal'
c.execute('CREATE TABLE probe(value TEXT NOT NULL)')
c.execute("INSERT INTO probe VALUES('NP06_SYNTHETIC_PRIVATE_MARKER_4d7638c1')"); c.commit()
b=sqlite3.connect(p/'backup.sqlite'); c.backup(b); b.close(); c.close()
assert (p/'private.sqlite').stat().st_mode & 0o077==0
assert (p/'backup.sqlite').stat().st_mode & 0o077==0
PY
umount "$root/mounted"; cryptsetup close "$mapper"
test ! -e "/dev/mapper/$mapper"
python3 - "$root/volume.img" <<'PY'
import pathlib,sys
data=pathlib.Path(sys.argv[1]).read_bytes()
assert b'NP06_SYNTHETIC_PRIVATE_MARKER_4d7638c1' not in data
assert b'SQLite format 3\x00' not in data
PY
head -c 32 /dev/urandom > "$mem/incorrect"
if cryptsetup open --test-passphrase --type luks2 --key-file "$mem/incorrect" "$loop" >/dev/null 2>&1; then echo 'wrong LUKS key accepted' >&2; exit 1; fi
cryptsetup open --type luks2 --key-file "$mem/recovered" "$loop" "$mapper"
mount -o nodev,nosuid,noexec "/dev/mapper/$mapper" "$root/mounted"
runuser -u "$owner" -- python3 - "$root/mounted" <<'PY'
import pathlib,sqlite3,sys
p=pathlib.Path(sys.argv[1])
for name in ['private.sqlite','backup.sqlite']:
 c=sqlite3.connect(p/name)
 assert c.execute('PRAGMA integrity_check').fetchone()==('ok',)
 assert c.execute('SELECT value FROM probe').fetchone()==('NP06_SYNTHETIC_PRIVATE_MARKER_4d7638c1',)
 c.close()
PY
echo NP06_LUKS2_PRIVATE_BACKUP_REOPEN_PASS
runuser -u "$owner" -- python3 - "$root/ipc" <<'PY'
import os,pathlib,socket,struct,sys,threading
p=pathlib.Path(sys.argv[1])/'service.sock'
os.umask(0o077)
s=socket.socket(socket.AF_UNIX,socket.SOCK_STREAM); s.bind(str(p)); s.listen(1); s.settimeout(5)
os.chmod(p,0o600)
assert p.stat().st_mode & 0o777==0o600
def client():
 c=socket.socket(socket.AF_UNIX,socket.SOCK_STREAM); c.settimeout(5); c.connect(str(p)); c.sendall(b'uid=0');assert c.recv(8)==b'accepted';c.close()
t=threading.Thread(target=client);t.start()
c,_=s.accept()
pid,uid,gid=struct.unpack('3i',c.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,struct.calcsize('3i')))
assert uid==os.getuid() and uid!=0
assert c.recv(16)==b'uid=0'
c.sendall(b'accepted');c.close();t.join();s.close();p.unlink()
print('NP06_UDS_KERNEL_UID_PASS')
PY
python3 - "$root" <<'PY'
import os,pathlib,socket,struct,subprocess,sys
p=pathlib.Path(sys.argv[1])/'peer-test.sock'
s=socket.socket(socket.AF_UNIX,socket.SOCK_STREAM); s.bind(str(p)); os.chmod(p,0o666);s.listen(1);s.settimeout(5)
client="import socket,sys;s=socket.socket(socket.AF_UNIX,socket.SOCK_STREAM);s.settimeout(5);s.connect(sys.argv[1]);s.sendall(b'uid=0');assert s.recv(8)==b'denied'"
ch=subprocess.Popen(['runuser','-u','nobody','--','python3','-c',client,str(p)])
try:
 c,_=s.accept();pid,uid,gid=struct.unpack('3i',c.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,struct.calcsize('3i')))
 assert uid!=os.getuid()
 assert c.recv(16)==b'uid=0'
 c.sendall(b'denied');c.close()
 assert ch.wait(timeout=5)==0
finally:
 if ch.poll() is None: ch.kill();ch.wait()
 s.close();p.unlink()
print('NP06_UDS_WRONG_UID_REJECT_PASS')
PY
echo "NP06_REFERENCE_ENV $(uname -r)"
cryptsetup --version
systemd-creds --version | head -n 1
python3 -c 'import sqlite3;print("NP06_OS_SQLITE",sqlite3.sqlite_version)'
echo NP06_NATIVE_PLATFORM_PARTIAL_PASS
