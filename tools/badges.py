"""The badges of the README, torn paper with live numbers. Standard library only: python badges.py <folder>"""
import json, math, os, sys, urllib.request
from pathlib import Path

REPO, INVITE, SETUP = 'thadoom/oxide20', '9DBsmCFhP7', 'Oxide20-Setup.exe'
INK, BONE, GOLD, BLUE = '#101e1c', '#f1e6c8', '#d4a03a', '#5a67f4'
DATA = json.loads(Path(__file__).with_name('glyphs.json').read_text(encoding='utf-8'))
WORDS = {
    'en': ['version', 'downloads', 'stars', 'on Discord', 'online now'],
    'it': ['versione', 'download', 'stelle', 'su Discord', 'online ora'],
}


def get(url):
    head = {'User-Agent': 'oxide20-badges'}
    if url.startswith('https://api.github.com/') and os.environ.get('GITHUB_TOKEN'):
        head['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    with urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=30) as answer:
        return json.load(answer)


def numbers():
    """In the order of WORDS. Any failure stops the run: the badges of before stay."""
    repo = get(f'https://api.github.com/repos/{REPO}')
    releases = get(f'https://api.github.com/repos/{REPO}/releases?per_page=100')
    latest = get(f'https://api.github.com/repos/{REPO}/releases/latest')
    discord = get(f'https://discord.com/api/v10/invites/{INVITE}?with_counts=true')
    downloads = sum(a['download_count'] for r in releases for a in r['assets'] if a['name'] == SETUP)
    return [latest['tag_name'].lstrip('v'), str(downloads), str(repo['stargazers_count']),
            str(discord['approximate_member_count']), str(discord['approximate_presence_count'])]


def wide(words, size):
    return sum(DATA['glyphs'][c][0] for c in words) * size / DATA['em']


def text(words, x, y, size, colour):
    k, out, at = size / DATA['em'], [], 0
    for c in words:
        advance, path = DATA['glyphs'][c]
        if path:
            out.append(f'<path transform="translate({at},0)" d="{path}"/>')
        at += advance
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({k:.5f},{-k:.5f})" fill="{colour}">{"".join(out)}</g>'


def torn(x, y, w, h):
    """Small uneven teeth along the four sides, always the same: as the menu of the game draws them."""
    corners, points = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], []
    for side in range(4):
        (ax, ay), (bx, by) = corners[side], corners[(side + 1) % 4]
        long = math.hypot(bx - ax, by - ay)
        teeth = max(int(long / 9), 2)
        ix, iy = -(by - ay) / long, (bx - ax) / long
        for i in range(teeth):
            d = abs(math.sin(i * 2.7 + side * 1.9)) * 2.2
            points.append(f'{ax + (bx - ax) * i / teeth + ix * d:.1f},{ay + (by - ay) * i / teeth + iy * d:.1f}')
    return ' '.join(points)


def badge(label, value, discord):
    size, high = 17, 40
    mark_w, mark_h, mark = DATA['mark']
    icon = 19 * mark_w / mark_h + 8 if discord else 0
    left = 16 + icon + wide(label, size)
    total = left + 12 + wide(value, size + 3) + 16
    paper, figure = (BLUE, '#ffffff') if discord else (INK, GOLD)
    box = f'{total + 3:.0f}'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{box}" height="{high + 5}" viewBox="0 0 {box} {high + 5}">',
           f'<polygon points="{torn(2, 4, total, high)}" fill="#000" opacity="0.3"/>',
           f'<polygon points="{torn(0, 0, total, high)}" fill="{BONE}"/>',
           f'<polygon points="{torn(3, 3, total - 6, high - 6)}" fill="{paper}"/>']
    if discord:
        out.append(f'<image x="14" y="{(high - 19) / 2}" width="{icon - 8:.1f}" height="19" href="data:image/png;base64,{mark}"/>')
    out.append(text(label, 16 + icon, 26, size, '#ffffff' if discord else BONE))
    out.append(text(value, left + 12, 27, size + 3, figure))
    return ''.join(out) + '</svg>\n'


def main(folder):
    folder.mkdir(parents=True, exist_ok=True)
    values = numbers()
    names = ['version', 'downloads', 'stars', 'discord', 'online']
    for tongue, labels in WORDS.items():
        for i, name in enumerate(names):
            (folder / f'{name}-{tongue}.svg').write_text(badge(labels[i], values[i], i > 2), encoding='utf-8')
    print(dict(zip(names, values)))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
