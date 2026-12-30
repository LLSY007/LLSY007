import json, re, urllib.request
from pathlib import Path
from datetime import datetime, timedelta, timezone
repos = {'guide':'ai-system-deployment-guide', 'dsh':'DSH-Plugin-Based-Relay-App-Quota-Reverse-Proxy', 'pet':'deskpet-kit'}
def render(text, fetch):
    for tag, name in repos.items():
        record = fetch(name)
        sha = record['sha']
        if not re.fullmatch('[0-9a-f]{40}', sha):
            raise ValueError('Invalid commit')
        dt = datetime.fromisoformat(record['commit']['committer']['date'].replace('Z','+00:00')).astimezone(timezone(timedelta(hours=8)))
        line = f'<!-- {tag} -->[{dt.year} 年 {dt.month} 月 {dt.day} 日更新](https://github.com/LLSY007/{name}/commit/{sha})<!-- /{tag} -->'
        text, count = re.subn(f'<!-- {tag} -->.*?<!-- /{tag} -->',line,text)
        if count != 1:
            raise ValueError(tag)
    return text
def fetch(name):
    with urllib.request.urlopen(f'https://api.github.com/repos/LLSY007/{name}/commits/main',timeout=15) as r:
        return json.load(r)
if __name__=='__main__':
    path = Path('README.md')
    path.write_text(render(path.read_text(),fetch))
