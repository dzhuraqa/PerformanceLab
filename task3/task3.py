import json
import sys


def add_values(values_file, tests_file, report_file):
    with open('tests.json', 'r') as f:
        tests = json.load(f)
    with open('values.json', 'r') as f:
        values = json.load(f)

    report = tests.copy()

    values_dict = {}
    stack = values.get('values', []).copy()

    while stack:
        v = stack.pop()
        if 'value' in v:
            values_dict[v['id']] = v['value']
        if 'values' in v:
            stack.extend(v['values'])

    stack = report.get('tests', []).copy()

    while stack:
        c = stack.pop()
        if c.get('id') in values_dict:
            c['value'] = values_dict[c['id']]
        if 'values' in c:
            stack.extend(c['values'])

    with open('report.json', 'w') as f:
        json.dump(report, f)


values_file = sys.argv[1]
tests_file = sys.argv[2]
report_file = sys.argv[3]

add_values(values_file, tests_file, report_file)
