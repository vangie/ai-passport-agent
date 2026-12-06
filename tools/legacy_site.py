#!/usr/bin/env python3
import argparse
from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parents[1]
LEGACY_HOSTNAME = 'ai-passport-openclaw.codelife.me'
STUDIO_URL = 'https://ai-passport-agent.codelife.me/'
VALET_URL = 'https://valet.codelife.me/folotoy-ai-passport/'


def build(output):
    output.mkdir(parents=True, exist_ok=True)
    source = ROOT / 'tools/legacy-site/index.html'
    for filename in ('index.html', '404.html'):
        shutil.copyfile(source, output / filename)
    (output / 'CNAME').write_text(f'{LEGACY_HOSTNAME}\n', encoding='utf-8')
    (output / '.nojekyll').write_text('', encoding='utf-8')


def redirect_studio(output):
    """Replace the standalone studio entry while keeping its published assets."""
    source = ROOT / 'tools/legacy-site/index.html'
    html = source.read_text(encoding='utf-8').replace(STUDIO_URL, VALET_URL)
    for filename in ('index.html', '404.html'):
        (output / filename).write_text(html, encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description='Stage the static legacy-domain redirect site.')
    parser.add_argument('--output', type=Path, default=ROOT / 'build/legacy-site')
    parser.add_argument('--redirect-studio', action='store_true', help='Redirect an existing standalone studio deployment to Valet.')
    arguments = parser.parse_args()
    if arguments.redirect_studio:
        redirect_studio(arguments.output)
    else:
        build(arguments.output)
    print(f'Legacy redirect site: {arguments.output}')


if __name__ == '__main__':
    main()
