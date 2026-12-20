"""Repeat the original search driver on row 27 only, without external inputs."""
from pathlib import Path
from datetime import datetime,timedelta,timezone
import argparse,os,shutil,subprocess,sys,tempfile

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("engine",choices=("window","replay"))
    args=parser.parse_args()
    name=args.engine
    sources=Path(__file__).resolve().parent
    old=sources/"original"
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        base=Path(tmp).resolve()
        for filename in ("sweep.py","aggregate.py","reference.py"):
            shutil.copyfile(old/filename,base/filename)
        # The coordinator always loads the earlier comparison list. Only
        # n=27 runs below. No earlier histogram is consulted in this mode.
        (base/"data").mkdir()
        earlier=[row.split() for row in (sources/"earlier.txt").read_text().splitlines()]
        if [int(row[0]) for row in earlier]!=list(range(1,27)):
            raise ValueError("earlier input order")
        (base/"data"/"b389690.txt").write_text("".join(f"{n} {p}\n" for n,p,_ in earlier[:22]))
        exe=base/name
        subprocess.run(["c++","-O3","-std=c++17",str(sources/(name+".cpp")),"-o",str(exe)],
                       check=True,timeout=90)
        end=(datetime.now(timezone.utc)+timedelta(minutes=15)).isoformat()
        subprocess.run([sys.executable,"-E","-s","-B","sweep.py",str(exe),"census",
                        end,"--start","27","--stop","27"],cwd=base,check=True,timeout=950,
                       stdout=sys.stderr)
        sys.stdout.buffer.write((base/"census"/"n27.txt").read_bytes())
if __name__=="__main__":
    main()
