"""Table formatting only; this module performs no scientific analysis."""
from html import escape


def result_table(rows):
    columns = [('variant', 'Variant'), ('am_pathogenicity', 'AlphaMissense'),
               ('am_source_class', 'Source class'), ('wt_plddt', 'WT pLDDT')]
    head = ''.join('<th>' + label + '</th>' for _, label in columns)
    body = ''.join('<tr>' + ''.join(
        '<td>' + escape('unavailable' if row[key] is None else str(row[key])) + '</td>'
        for key, _ in columns) + '</tr>' for row in rows)
    return ('<style>.variant-table{border-collapse:collapse;font:17px/1.5 Arial,sans-serif;}'
            '.variant-table th,.variant-table td{border:1px solid #ccd9df;padding:10px 16px;text-align:left;}'
            '.variant-table th{background:#153b50;color:white;}'
            '.variant-table tr:nth-child(even){background:#f0f6f7;}</style>'
            '<table class="variant-table"><thead><tr>' + head + '</tr></thead><tbody>'
            + body + '</tbody></table>')
