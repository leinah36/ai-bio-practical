# AI Bio Practical: Interpreting protein variant predictions

A guided cell-biology practical that connects released AlphaMissense predictions
and AlphaFold wild-type structural-confidence annotations with a controlled
experimental question.

## Teaching materials

- [Classroom page](index.html)
- [Notebook](materials/ai_bio_variant_practical.ipynb)
- [Korean beginner guide](materials/beginner_guide.md)
- [Readable Python source](materials/stemcell_ai_beginner.py)
- [Saved p53 and KRAS results](materials/saved_results.html)
- [Source attribution and terms](materials/SOURCES_AND_TERMS.md)

## Running the practical

Open the notebook in Google Colab or Jupyter and run every cell from the top.
The prepared p53 and KRAS examples contain their required code and public data.
Execution uses an ordinary CPU. No model is trained or newly inferred here.
The static classroom website itself does not execute Python.

Students change the canonical human protein accession and the missense variant
list, interpret the output, and propose an experiment with a suitable control.
Support for other proteins requires compatible full-length canonical human
AlphaFold DB and AlphaMissense data.

## Scope and verification

The workflow checks reference matching and joins released annotations. It does
not calculate DNA-binding affinity, predict stem-cell phenotype severity, or
certify cell quality. Local execution was checked for the two prepared examples;
this is separate from validation of a new biological predictor. The original
Colab menu screenshots illustrate navigation, not execution of this notebook.

## Hosting

Publish the repository root from the main branch with GitHub Pages.
An index.html and .nojekyll file are included. All website assets use local paths.
The current page provides Download the notebook and Open Google Colab buttons.
Upload the downloaded notebook in Colab, then run every cell. A direct notebook
shortcut can be added after the repository URL is confirmed.

## Acknowledgment

This teaching prototype was prepared with AI-assisted coding. The lesson focuses
on biological interpretation, transparent data provenance, and experimental design.
Original prediction data retain their upstream attribution and license terms.
