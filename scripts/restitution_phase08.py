"""Adapte les liens des rapports à leur affichage depuis notebooks/."""
import os
import re
from cadre_exploration import ROOT

def notebook_markdown(name):
    source=ROOT/'docs'/name
    def replace(match):
        link=match.group(1)
        if link.startswith(('https://','http://','#')):
            return match.group(0)
        path,sep,anchor=link.partition('#')
        target=(source.parent/path).resolve()
        assert target.is_file(), link
        relative=os.path.relpath(target,ROOT/'notebooks')
        return ']('+relative+(sep+anchor if sep else '')+')'
    return re.sub(r'\]\(([^)]+)\)',replace,source.read_text())
