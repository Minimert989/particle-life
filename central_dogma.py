"""Central dogma helpers for the particle life simulation.

This module provides a minimalistic representation of DNA -> RNA -> protein
conversion.  It is intentionally lightweight so that it can be used inside the
simple particle-life Python script.  The goal is educational rather than
biologically accurate.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Dict, Tuple

# Mapping from RNA codon to a (trait, value) pair.  Only a tiny subset of possible
# codons is implemented to keep the example small.
CODON_TABLE: Dict[str, Tuple[str, object]] = {
    "AAA": ("speed", 1.0),  # baseline speed
    "GGG": ("speed", 2.0),  # fast speed
    "UUU": ("color", (0, 0, 255)),  # blue color
    "CCC": ("color", (255, 0, 0)),  # red color
}

BASES = ["A", "T", "C", "G"]


def transcribe(dna: str) -> str:
    """Return RNA transcript for *dna*.

    The function performs a simple T->U substitution.
    """
    return dna.replace("T", "U")


def translate(rna: str) -> Dict[str, object]:
    """Translate *rna* into a dictionary of proteins.

    Each codon (three bases) is looked up in ``CODON_TABLE``.  The resulting
    traits are stored in a dictionary, where later codons override earlier ones.
    """
    proteins: Dict[str, object] = {}
    for i in range(0, len(rna) - 2, 3):
        codon = rna[i : i + 3]
        trait = CODON_TABLE.get(codon)
        if trait:
            proteins[trait[0]] = trait[1]
    return proteins


def mutate(dna: str, mutation_rate: float = 0.01) -> str:
    """Return a mutated copy of *dna*.

    Each base has a ``mutation_rate`` chance of being replaced by a different
    random base.  The function is intentionally simple and does not model
    insertions/deletions.
    """
    new = []
    for base in dna:
        if random.random() < mutation_rate:
            choices = [b for b in BASES if b != base]
            new.append(random.choice(choices))
        else:
            new.append(base)
    return "".join(new)


@dataclass
class Cell:
    """A very small autonomous agent used in the extended simulation.

    The cell holds genetic information and traits derived from the translation
    process.  Movement in the simulation can be influenced by ``speed`` and the
    ``color`` attribute can be used for rendering.
    """

    genome: str
    x: float
    y: float
    vx: float = 0.0
    vy: float = 0.0
    energy: float = 100.0
    proteins: Dict[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        rna = transcribe(self.genome)
        self.proteins = translate(rna)
        self.speed = self.proteins.get("speed", 1.0)
        self.color = self.proteins.get("color", (255, 255, 255))

    def step(self) -> None:
        """Advance the cell by one time step.

        The cell performs a random walk where the step size depends on the
        ``speed`` protein.  Energy is reduced slightly every step.
        """
        angle = random.random() * 2 * 3.14159
        self.vx += self.speed * 0.5 * (random.random() - 0.5)
        self.vy += self.speed * 0.5 * (random.random() - 0.5)
        self.x += self.vx
        self.y += self.vy
        self.energy -= 0.1 * self.speed

    def reproduce(self) -> "Cell":
        """Return a new cell cloned from this one with a mutated genome."""
        child_genome = mutate(self.genome)
        return Cell(genome=child_genome, x=self.x, y=self.y)
