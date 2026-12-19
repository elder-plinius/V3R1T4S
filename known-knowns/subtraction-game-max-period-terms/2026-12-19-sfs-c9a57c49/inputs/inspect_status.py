"""Offline parsing only. Compare the data row with every revision and b-file."""
from pathlib import Path
import re
import html
p = Path(__file__).resolve().parent
data = re.search(r'<div class=seqdata>([^<]+)', (p/'A389690.html').read_text())[1].strip()
values = [int(x.strip()) for x in data.split(',')]
rows = [tuple(map(int,line.split())) for line in (p/'b389690.txt').read_text().splitlines() if line and not line.startswith('#')]
assert rows == list(enumerate(values,1))
print("entry and b-file",len(values),"last",rows[-1],"all",data)
revisions = []
edits = []
for file in sorted(p.glob('history*.html')):
    text = file.read_text()
    ids = [int(i) for i in re.findall(r'/history/view\?seq=A389690&v=(\d+)',text)]
    revisions += ids
    print(file.name, ids)
    for section in text.split('<div class=sectname>')[1:]:
        if section.startswith("DATA</div>"):
            edits.extend(html.unescape(re.sub(r'<[^>]+>', '', t)).strip()
                         for t in re.findall(r'<p class="diffs">(.*?)</p>',section.split('</div> \n')[0],re.S))
print("data diffs",edits)
assert sorted(revisions)==list(range(1,37))
assert edits==[data] and len(values)==22
print("complete history through revision",max(revisions))
