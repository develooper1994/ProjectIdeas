import ctypes as c,errno,os,sys,socket,subprocess,time,resource,json
def limit():
 lib=c.CDLL('libseccomp.so.2')
 lib.seccomp_init.restype=c.c_void_p
 ctx=c.c_void_p(lib.seccomp_init(0x7fff0000))
 if not ctx:raise RuntimeError('seccomp init failed')
 for name in (b'socket',b'connect',b'io_uring_setup'):
  nr=lib.seccomp_syscall_resolve_name(name)
  if nr<0 or lib.seccomp_rule_add(ctx,0x50000|errno.EPERM,nr,0):raise RuntimeError('rule failed')
 if lib.seccomp_load(ctx):raise RuntimeError('load failed')
 lib.seccomp_release(ctx)
 for fam in (socket.AF_INET,socket.AF_INET6,socket.AF_UNIX):
  try:socket.socket(fam)
  except PermissionError as e:
   if e.errno!=errno.EPERM:raise
  else:raise RuntimeError('unexpected socket success')
start=time.monotonic()
r=subprocess.run(sys.argv[1:],preexec_fn=limit,stdin=subprocess.DEVNULL,close_fds=True)
print(json.dumps(dict(exit=r.returncode,elapsed_s=round(time.monotonic()-start,3),maxrss_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)),flush=True)
sys.exit(r.returncode)
