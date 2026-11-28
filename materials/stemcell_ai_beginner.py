"""Read released AI predictions for canonical human missense variants.

The teaching function is annotate_variants(accession, variants).
It checks the input and joins existing annotations. It does not train an AI
model, run AlphaFold, or predict cell growth or experimental success.
Python 3.10+; standard library only.
"""
from pathlib import Path
import csv
import hashlib
import json
import math
import re

ACCESSION = re.compile(r'(?:[OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9](?:[A-Z][A-Z0-9]{2}[0-9]){1,2})\Z')
SUBSTITUTION = re.compile(r'([ACDEFGHIKLMNPQRSTVWY])([1-9][0-9]*)([ACDEFGHIKLMNPQRSTVWY])\Z')
SOURCE_CLASSES = {'LPath', 'Amb', 'LBen',
                  'likely_pathogenic', 'ambiguous', 'uncertain', 'likely_benign'}
SOURCE_FILES = ('metadata.json', 'confidence.json', 'alphamissense.csv')


def canonical_accession(accession):
    """Require a UniProt accession such as P04637, rather than a gene name."""
    accession = str(accession).strip().upper()
    if not ACCESSION.fullmatch(accession):
        raise ValueError('Use a canonical UniProt accession, e.g. P04637. Gene names and isoform suffixes are unsupported.')
    return accession


def _parse_variant(variant, sequence):
    """Check one-letter notation and the original residue at this position."""
    variant = str(variant).strip().upper()
    match = SUBSTITUTION.fullmatch(variant)
    if not match:
        raise ValueError(f'{variant}: use missense notation such as R175H.')
    original, position, replacement = match.group(1), int(match.group(2)), match.group(3)
    if position > len(sequence):
        raise ValueError(f'{variant}: position exceeds the {len(sequence)}-residue canonical sequence.')
    if sequence[position - 1] != original:
        raise ValueError(f'{variant}: reference mismatch. Residue {position} is {sequence[position - 1]}.')
    if original == replacement:
        raise ValueError(f'{variant}: the amino acid has not changed.')
    return variant, position


def _load_snapshot(accession, data_dir):
    """Load and check the saved official-source files. No network connection."""
    folder = Path(data_dir) / accession
    if not folder.is_dir():
        raise FileNotFoundError(f'No saved dataset for {accession}. Run download_snapshot for this accession first.')
    manifest = json.loads((folder / 'source_manifest.json').read_text(encoding='utf-8'))
    for name in SOURCE_FILES:
        actual = hashlib.sha256((folder / name).read_bytes()).hexdigest()
        if actual != manifest['files'][name]['sha256']:
            raise ValueError(f'Source file changed: {name}. Resolve its provenance before using it.')
    metadata = json.loads((folder / 'metadata.json').read_text(encoding='utf-8'))
    sequence = metadata.get('sequence', metadata.get('uniprotSequence', ''))
    start = metadata.get('sequenceStart', metadata.get('uniprotStart'))
    end = metadata.get('sequenceEnd', metadata.get('uniprotEnd'))
    if metadata.get('uniprotAccession') != accession or metadata.get('taxId') != 9606:
        raise ValueError('The snapshot must match the requested canonical human protein.')
    if not sequence or start != 1 or end != len(sequence) or metadata.get('isComplex', False):
        raise ValueError('Use one complete canonical protein. Fragments and complexes are unsupported.')
    confidence_json = json.loads((folder / 'confidence.json').read_text(encoding='utf-8'))
    positions, values = confidence_json['residueNumber'], confidence_json['confidenceScore']
    if len(positions) != len(values) or len(set(positions)) != len(positions):
        raise ValueError('Inconsistent residue records in the confidence file.')
    confidence = {}
    for position, value in zip(positions, values):
        if not isinstance(position, int) or not 1 <= position <= len(sequence):
            raise ValueError('Confidence numbering does not match the canonical sequence.')
        value = float(value)
        if not math.isfinite(value) or not 0 <= value <= 100:
            raise ValueError('A WT pLDDT value is outside its expected range.')
        confidence[position] = value
    annotations = {}
    with (folder / 'alphamissense.csv').open(encoding='utf-8', newline='') as handle:
        reader = csv.DictReader(handle)
        if not {'protein_variant', 'am_pathogenicity', 'am_class'}.issubset(reader.fieldnames or []):
            raise ValueError('The AlphaMissense file has unsupported column names.')
        for row in reader:
            variant, _ = _parse_variant(row['protein_variant'], sequence)
            score = float(row['am_pathogenicity'])
            if variant in annotations or not math.isfinite(score) or not 0 <= score <= 1:
                raise ValueError(f'Duplicate or invalid prediction for {variant}.')
            if row['am_class'] not in SOURCE_CLASSES:
                raise ValueError(f'Unknown AlphaMissense class for {variant}.')
            annotations[variant] = row
    return sequence, annotations, confidence


def annotate_variants(accession, variants, data_dir='data'):
    """Check variants and return a table of released AlphaMissense and WT pLDDT values.

    Inputs: canonical human UniProt accession, list of missense substitutions.
    Output: a list of row dictionaries, preserving the input order.
    Source prediction classes are retained; unavailable values stay None.
    WT pLDDT remains separate and never changes the source classification.
    """
    accession = canonical_accession(accession)
    if isinstance(variants, str) or not variants:
        raise ValueError("Provide a nonempty list, e.g. ['R175H', 'R248W'].")
    sequence, annotations, confidence = _load_snapshot(accession, data_dir)
    rows, seen = [], set()
    for value in variants:
        variant, position = _parse_variant(value, sequence)
        if variant in seen:
            raise ValueError(f'Duplicate input: {variant}.')
        seen.add(variant)
        prediction = annotations.get(variant)
        rows.append({
            'accession': accession,
            'variant': variant,
            'am_pathogenicity': prediction['am_pathogenicity'] if prediction else None,
            'am_source_class': prediction['am_class'] if prediction else None,
            'wt_plddt': round(confidence[position], 2) if position in confidence else None,
        })
    return rows


def save_csv(rows, filename='variant_results.csv'):
    """Save the displayed values as a table. Missing values remain empty."""
    if not rows:
        raise ValueError('No rows to save.')
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return path


if __name__ == '__main__':
    # After extracting the course ZIP, run this file from the extracted folder.
    result = annotate_variants('P04637', ['R175H', 'R248W', 'G245S', 'S96A', 'S96H'])
    for row in result:
        print(row)
    print('Saved:', save_csv(result))
