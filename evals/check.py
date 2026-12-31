"""Run fixture checks or screen a JSON mapping of case IDs to model outputs."""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
cases = json.loads((root / 'evals/cases.json').read_text(encoding='utf8'))


def errors(case, output):
    if not isinstance(output, str) or not output.strip():
        return ['missing text']
    text = output.casefold()

    def contains(term):
        if not term.isalnum() and len(term) == 1:
            return term in text
        return re.search(r'(?<!\w)' + re.escape(term.casefold()) + r'(?!\w)', text)

    missing = ['missing ' + '/'.join(group) for group in case['keep']
               if not any(contains(word) for word in group)]
    return missing + ['review ' + term for term in case['avoid'] if contains(term)]


def main():
    ids = {case['id'] for case in cases}
    if len(ids) != len(cases) or not ids:
        sys.exit('Missing or duplicate cases')
    if len(sys.argv) == 1:
        print('Checking reference answers and repository integrity only')
        for page in root.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding='utf8')):
                if '://' not in link and not (page.parent / link).is_file():
                    sys.exit(f'Broken link in {page.name} — {link}')
        for case in cases:
            if not errors(case, 'unrelated output'):
                sys.exit('Missing negative control')
            for term in case['avoid']:
                if not errors(case, case['example'] + ' ' + term):
                    sys.exit('Failed intrusion control')
        outputs = {case['id']: case['example'] for case in cases}
    elif len(sys.argv) == 2:
        outputs = json.loads(Path(sys.argv[1]).read_text(encoding='utf8'))
        if not isinstance(outputs, dict) or set(outputs) != ids:
            sys.exit('Supply exactly one answer per case ID')
    else:
        sys.exit('Usage: python3 evals/check.py [answers.json]')
    failed = 0
    for case in cases:
        issues = errors(case, outputs[case['id']])
        print(case['id'], ', '.join(issues) or 'OK')
        failed += bool(issues)
    return int(failed > 0)


if __name__ == '__main__':
    sys.exit(main())
