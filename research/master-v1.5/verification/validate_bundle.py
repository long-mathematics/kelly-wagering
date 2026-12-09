"""Structural and archival validation; not a mathematical theorem checker."""
from __future__ import annotations
from pathlib import Path
import hashlib,json,re,difflib
ROOT=Path(__file__).resolve().parent.parent
MASTER=ROOT/'kelly_master_research_2026-10-16_v1_5.md'
PARENT=ROOT/'previous/kelly_master_research_2026-10-16_v1_4.md'
OLD=ROOT/'previous/kelly_master_research_2026-10-15_v1_1.md'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def delimiters(s):
    fences=[x for x in s.splitlines() if x.startswith('```')]
    return {'display_open':s.count('\\['),'display_close':s.count('\\]'),
            'inline_open':s.count('\\('),'inline_close':s.count('\\)'),
            'fence_count':len(fences)}

s=MASTER.read_text();base=PARENT.read_text()
assert sha(PARENT)=='698ce8cb38cae4ae8a7dcf022414cf24f211e5c9d726402521ef48638e948d20'
assert sha(OLD)=='67b893af01ae11c7d86338840c839d901528eee90eff1a117d888647b1100376'
anchors=re.findall(r'<a id="([^"]+)"></a>',s)
assert len(anchors)==len(set(anchors))
navs=re.findall(r'\]\(#([^\)]+)\)',s)
assert set(navs)<=set(anchors)
main_numbers=[int(x) for x in re.findall(r'^## (\d+)\.',s,re.M)]
assert main_numbers==list(range(27)),main_numbers
for head in ['### 17.11','### 19.10','### 20.9','### 26.1','### 26.12']:
    assert head in s
old_claims=re.findall(r'^\| ([A-Z]+-\d+[a-z]?):.*$',base,re.M)
for claim in old_claims:assert '| '+claim+':' in s,claim
new_claims=['TK-'+str(j) for j in range(1,8)]+['WP-'+str(j) for j in range(1,4)]+['OC-1']
for claim in new_claims:
    assert s.count('| '+claim+':')==1,claim
    assert claim in s[s.index('## 26.'):] # header, discussion or formula citation
for i in range(1,106):
    assert len(re.findall(r'^\| C'+str(i).zfill(2)+r' \|',s,re.M))==1,i
# Existing claim and correction rows retain their exact text.
old_rows=[x for x in base.splitlines() if re.match(r'^\| (?:C\d+ \||[A-Z]+-\d+[a-z]?:)',x)]
assert all(x in s.splitlines() for x in old_rows)
D=delimiters(s);DB=delimiters(base)
assert D['display_open']==D['display_close'],D
assert D['inline_open']==D['inline_close'],D
assert D['fence_count']%2==0,D
assert s.count('**End of master research record.**')==1
assert s.rstrip().endswith('**End of master research record.**')
newsec=s[s.index('<a id="sec-wps-algorithms"></a>'):]
tags=re.findall(r'\\tag\{([^}]+)\}',newsec)
assert len(tags)==len(set(tags))
required=['AUDIT_v1_5.md','CHANGELOG_v1_5.md','BUNDLE_README.md',
    'sources/place_show_wps_kelly_progress_updated.tex','sources/wps_conversation_claims.md',
    'verification/structured_oracles.py','verification/counterexample.py','verification/v1_5_checks.py',
    'verification/v1_5_results.json','verification/greedy_counterexample_certificate.json',
    'assemble_v1_5.py','section26.md']
assert all((ROOT/x).is_file() for x in required)
expected=''.join(difflib.unified_diff(base.splitlines(keepends=True),s.splitlines(keepends=True),
    fromfile=PARENT.name,tofile=MASTER.name))
assert (ROOT/'changes_v1_4_to_v1_5.diff').read_text()==expected
source=ROOT/'sources/place_show_wps_kelly_progress_updated.tex'
assert source.stat().st_size==45316
# Optional runtime-original comparisons; omitted when archive is moved elsewhere.
comparisons={}
for original,archived in [('/mnt/data/kelly_master_research_2026-10-16_v1_4.md',PARENT),
                         ('/mnt/data/kelly_master_research_2026-10-15_v1_1.md',OLD),
                         ('/mnt/data/wps_sources/place_show_wps_kelly_progress_updated.tex',source)]:
    orig=Path(original)
    if orig.exists():
        assert orig.read_bytes()==archived.read_bytes()
        comparisons[archived.name]='byte-identical to available runtime original'
# Enumerate a limited set of inherited unavailable historical paths explicitly;
# their absence is documented, not misclassified as new broken artifacts.
historical_missing=[x for x in ['verification/v1_4_checks.py','sources/S1_support_geometry.md',
   'CHANGELOG_v1_4.md','AUDIT_v1_4.md','revision_manifest_v1_4.json'] if not(ROOT/x).exists()]
result={'passed':True,'parent_sha256':sha(PARENT),'older_checkpoint_sha256':sha(OLD),
        'source_sha256':sha(source),'master_sha256':sha(MASTER),'master_lines':len(s.splitlines()),
        'new_section_lines':len(newsec.splitlines()),'anchors':len(anchors),
        'navigation_links_checked':len(navs),'new_claim_ids':new_claims,
        'preserved_old_index_and_correction_rows':len(old_rows),
        'correction_ids':'C01-C105','math_and_code_delimiters':D,
        'parent_delimiters':DB,'new_equation_tags':len(tags),
        'runtime_original_comparisons':comparisons,'documented_historical_missing_examples':historical_missing,
        'limitations':['Structural validation is not mathematical proof checking.',
                       'Inherited unavailable relative archives are explicitly historical.',
                       'The manifest is generated after validation to avoid self-reference.']}
(ROOT/'verification/structural_validation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
