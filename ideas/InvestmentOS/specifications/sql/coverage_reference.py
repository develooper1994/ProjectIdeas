"""Design-only coverage interval oracle; not product code or full SQL schema."""
import random
import sqlite3

# Integer ticks represent ordered boundaries of one frozen source calendar.
# Windows are half-open; only positively verified complete windows count.
def watermark(origin, intervals):
    end = origin
    for lo, hi in sorted(intervals):
        if lo >= hi:
            raise ValueError('invalid interval')
        if hi <= end:
            continue
        if lo > end:
            break
        end = hi
    return end

CASES = [
    (0, [], 0), (0, [(2,4)], 0), (0, [(0,2)], 2),
    (0, [(0,2),(3,5)], 2), (0, [(3,5),(0,2),(2,3)], 5),
    (0, [(0,4),(1,3),(4,7)], 7), (2, [(0,1),(1,4)], 4),
    (0, [(0,2),(0,2)], 2), (0, [(-2,1),(1,3)], 3),
    (5, [(0,5),(6,9)], 5), (0, [(0,1),(2,4),(4,7)], 1),
]

def main():
    for start, spans, expected in CASES:
        assert watermark(start, spans)==expected
    # Deliberately generate valid bounded synthetic intervals only.
    rng=random.Random(42017)
    for _ in range(1000):
        spans=[]
        for _ in range(rng.randrange(30)):
            a,b=sorted(rng.sample(range(-5,31),2)); spans.append((a,b))
        start=rng.randrange(10)
        covered={x for a,b in spans for x in range(a,b)}
        expected=start
        while expected in covered: expected+=1
        assert watermark(start,spans)==expected
        rng.shuffle(spans)
        assert watermark(start,spans)==expected
    # Reduced SQLite transaction model: separate source coverage key and epoch.
    db=sqlite3.connect(':memory:',isolation_level=None)
    db.executescript('''CREATE TABLE evidence(k TEXT NOT NULL,epoch INTEGER NOT NULL,lo INTEGER NOT NULL,hi INTEGER NOT NULL,complete INTEGER NOT NULL CHECK(complete IN(0,1)),PRIMARY KEY(k,epoch,lo,hi),CHECK(lo<hi)) STRICT;
CREATE TABLE projection(k TEXT PRIMARY KEY,epoch INTEGER NOT NULL,start INTEGER NOT NULL,watermark INTEGER NOT NULL,CHECK(watermark>=start)) STRICT;
CREATE TABLE outbox(id TEXT PRIMARY KEY) STRICT;
INSERT INTO projection VALUES('a',1,0,0),('b',1,0,0);''')
    def publish(key,epoch,lo,hi,complete,event,fail=False):
        db.execute('BEGIN IMMEDIATE')
        try:
            current,start,old=db.execute('SELECT epoch,start,watermark FROM projection WHERE k=?',(key,)).fetchone()
            if epoch!=current: raise ValueError('STALE')
            db.execute('INSERT INTO evidence VALUES(?,?,?,?,?)',(key,epoch,lo,hi,complete))
            new=watermark(start,db.execute('SELECT lo,hi FROM evidence WHERE k=? AND epoch=? AND complete=1',(key,epoch)).fetchall())
            assert new>=old
            db.execute('UPDATE projection SET watermark=? WHERE k=?',(new,key))
            db.execute('INSERT INTO outbox VALUES(?)',(event,))
            if fail: raise RuntimeError('injected')
            db.commit()
        except BaseException: db.rollback();raise
    def w(key):return db.execute('SELECT watermark FROM projection WHERE k=?',(key,)).fetchone()[0]
    publish('a',1,2,4,1,'late'); assert w('a')==0
    publish('a',1,0,2,0,'partial'); assert w('a')==0
    publish('b',1,0,2,1,'other'); assert w('a')==0 and w('b')==2
    try: publish('a',1,0,1,1,'rollback',True)
    except RuntimeError: pass
    else: raise AssertionError('rollback')
    assert w('a')==0 and db.execute("SELECT count(*) FROM outbox WHERE id='rollback'").fetchone()==(0,)
    publish('a',1,0,1,1,'repair1'); assert w('a')==1
    publish('a',1,1,2,1,'repair2'); assert w('a')==4
    db.execute("UPDATE projection SET epoch=2,watermark=start WHERE k='a'")
    try: publish('a',1,4,6,1,'stale')
    except ValueError as e: assert str(e)=='STALE'
    else: raise AssertionError('stale')
    assert w('a')==0 and w('b')==2
    publish('a',2,0,1,1,'epoch2'); assert w('a')==1
    assert db.execute('PRAGMA integrity_check').fetchone()==('ok',)
    print(sqlite3.sqlite_version, '11 known answers, 1000 seeded differential cases (2 permutations each), 9 reduced SQL scenario checks passed')
if __name__=='__main__':main()
