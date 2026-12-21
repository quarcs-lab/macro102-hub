"""Package only public runtime files for GitHub Pages."""
import shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'dist'
if D.exists():shutil.rmtree(D)
D.mkdir()
for f in R.glob('*.html'):shutil.copy2(f,D/f.name)
for lang in ['es','ja']:shutil.copytree(R/lang,D/lang)   # the Spanish and Japanese home pages
for name in ['assets','audio-player','data','digests']:shutil.copytree(R/name,D/name,dirs_exist_ok=True)
# digests/: the hosted weekly macro digests (scripts/build_digest.py)
# For AI: the book's AI files, llms.txt and the MCP server's wheel (scripts/build_ai.py, mcp/README.md)
shutil.copytree(R/'ai',D/'ai')
shutil.copytree(R/'mcp-dist',D/'mcp')
for name in ['llms.txt','llms-full.txt','robots.txt']:shutil.copy2(R/name,D/name)
(D/'.nojekyll').touch()
print('Packaged dist/')
