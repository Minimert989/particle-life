import re

import pytest

from central_dogma import transcribe, translate, mutate, CODON_TABLE


def test_transcribe_simple():
    dna = "AAATTTGGG"
    assert transcribe(dna) == "AAAUUUGGG"


def test_translate_known_codons():
    rna = "AAAUUUCCC"
    proteins = translate(rna)
    assert proteins["speed"] == CODON_TABLE["AAA"][1]
    assert proteins["color"] == CODON_TABLE["CCC"][1]


def test_mutate_changes_base():
    dna = "AAAA"
    mutated = mutate(dna, mutation_rate=1.0)
    # Every base should change because mutation_rate=1.0
    assert mutated != dna
    assert re.fullmatch(r"[ATCG]{4}", mutated)
