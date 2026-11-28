# Data sources, attribution and terms

## AlphaFold Database

Prepared snapshots are downloaded from the AlphaFold Protein Structure Database, provided by Google DeepMind and EMBL-EBI. AlphaFold Data Copyright (2021) DeepMind Technologies Limited. The official database provides predictions under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [official licence and disclaimer](https://alphafold.ebi.ac.uk/assets/License-Disclaimer.pdf), [database download information](https://alphafold.ebi.ac.uk/download), and [EMBL-EBI terms of use](https://www.ebi.ac.uk/about/terms-of-use/).

- Jumper J. et al. Highly accurate protein structure prediction with AlphaFold. *Nature* (2021). https://doi.org/10.1038/s41586-021-03819-2
- Database attribution and current citation guidance: https://alphafold.ebi.ac.uk/
- p53 P04637: https://alphafold.ebi.ac.uk/entry/P04637
- Canonical KRAS P01116: https://alphafold.ebi.ac.uk/entry/P01116

## AlphaMissense

AlphaMissense predictions Copyright (2023) DeepMind Technologies Limited. The [official AlphaMissense repository](https://github.com/google-deepmind/alphamissense/blob/main/README.md) releases prediction data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This classroom package uses released prediction values; it does not contain or execute the trained AlphaMissense model. The Python annotation helper is independent teaching code, not the original model implementation.

- Cheng J. et al. Accurate proteome-wide missense variant effect prediction with AlphaMissense. *Science* (2023). https://doi.org/10.1126/science.adg7492
- p53 substitution data: https://alphafold.ebi.ac.uk/files/AF-P04637-F1-aa-substitutions.csv
- KRAS substitution data: https://alphafold.ebi.ac.uk/files/AF-P01116-F1-aa-substitutions.csv
- Official interpretation guide: https://www.ebi.ac.uk/training/online/courses/alphafold/classifying-the-effects-of-missense-variants-using-alphamissense/understanding-pathogenicity-scores-from-alphamissense/

## Changes made in this teaching package

The downloaded confidence and substitution files retain their source values. Metadata JSON selects the canonical human API record; the full API response is retained in the full download. The output selects learner-requested substitutions, retains the source prediction class, and displays WT pLDDT to two decimal places. No new AI score is calculated. Coordinate files are preserved for provenance in the full ZIP but are not used to calculate affinity or mutant structure changes.

The Notebook compresses ordinary source/data files for self-contained execution and omits unused PDB/API files from its embedded archive. The full ZIP includes the original snapshots and manifests. Each source manifest records the actual URL, retrieval time and SHA-256 hash.

These teaching materials are not endorsed by the model or database providers. Predictions are provided by their sources as research/modeling information with uncertainty; this exercise is not a clinical diagnostic system.

## Opening and execution documentation

- Colab FAQ: https://research.google.com/colaboratory/faq.html?hl=en
- Jupyter Notebook documentation: https://jupyter-notebook.readthedocs.io/en/stable/notebook.html

Official terms were checked on 2026-11-28. When redistributing the data, retain attribution, licence links and this description of the transformations.
