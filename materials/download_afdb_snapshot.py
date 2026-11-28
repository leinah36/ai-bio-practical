"""Optional preparation for another canonical human protein.

Download released AFDB/AlphaMissense files from official HTTPS URLs.
This is a data download, not model training or new inference.
"""
from pathlib import Path
import datetime as dt
import hashlib
import json
import tempfile
import urllib.parse
import urllib.request

from stemcell_ai_beginner import canonical_accession, _load_snapshot


def _official_bytes(url):
    allowed = {'alphafold.ebi.ac.uk', 'www.alphafold.ebi.ac.uk'}
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != 'https' or parsed.hostname not in allowed:
        raise ValueError('Expected an official AlphaFold Database HTTPS URL.')
    with urllib.request.urlopen(url, timeout=30) as response:
        final = urllib.parse.urlparse(response.geturl())
        if final.scheme != 'https' or final.hostname not in allowed:
            raise ValueError('Unexpected download redirect.')
        return response.read()


def download_snapshot(accession, data_dir='data'):
    """Download one available full canonical human model and released predictions.

    Existing snapshots are checked and reused. The function does not replace
    them with newer online versions during a classroom exercise.
    """
    accession = canonical_accession(accession)
    base = Path(data_dir)
    destination = base / accession
    if destination.exists():
        _load_snapshot(accession, base)
        return destination
    api_url = 'https://alphafold.ebi.ac.uk/api/prediction/' + accession
    api_bytes = _official_bytes(api_url)
    records = json.loads(api_bytes)
    matches = []
    for record in records:
        sequence = record.get('sequence', record.get('uniprotSequence', ''))
        if (record.get('uniprotAccession') == accession
                and record.get('taxId') == 9606
                and not record.get('isComplex', False)
                and record.get('sequenceStart', record.get('uniprotStart')) == 1
                and record.get('sequenceEnd', record.get('uniprotEnd')) == len(sequence)):
            matches.append(record)
    if len(matches) != 1:
        raise ValueError('No unique complete canonical human model is available for this accession.')
    metadata = matches[0]
    if not metadata.get('amAnnotationsUrl') or not metadata.get('plddtDocUrl'):
        raise ValueError('The required AlphaMissense/confidence files are unavailable. Do not invent scores.')
    urls = {'metadata.json': api_url, 'confidence.json': metadata['plddtDocUrl'],
            'alphamissense.csv': metadata['amAnnotationsUrl'], 'api_response.json': api_url}
    blobs = {
        'metadata.json': (json.dumps(metadata, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode(),
        'confidence.json': _official_bytes(urls['confidence.json']),
        'alphamissense.csv': _official_bytes(urls['alphamissense.csv']),
        'api_response.json': api_bytes,
    }
    retrieved = dt.datetime.now(dt.timezone.utc).isoformat()
    manifest = {'accession': accession, 'retrieved_utc': retrieved,
        'files': {name: {'source_url': urls[name], 'sha256': hashlib.sha256(data).hexdigest(),
                         'retrieved_utc': retrieved,
                         'derivation': 'Selected canonical API record' if name == 'metadata.json' else 'Downloaded bytes'}
                  for name, data in blobs.items()}}
    base.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='snapshot_', dir=base) as temporary:
        candidate = Path(temporary) / accession
        candidate.mkdir()
        for name, data in blobs.items():
            (candidate / name).write_bytes(data)
        (candidate / 'source_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
        _load_snapshot(accession, temporary)
        candidate.rename(destination)
    return destination
