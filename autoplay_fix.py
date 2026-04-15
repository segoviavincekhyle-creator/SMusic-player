from pathlib import Path
root = Path('.')
updated = []
for path in root.rglob('*.html'):
    if path.name == 'index.html':
        continue
    text = path.read_text(encoding='utf-8')
    if '<audio controls autoplay>' in text:
        continue
    new = text.replace('<audio controls>', '<audio controls autoplay>')
    if new != text:
        path.write_text(new, encoding='utf-8')
        updated.append(str(path))
print('updated', len(updated), 'files')
for u in updated:
    print(u)
