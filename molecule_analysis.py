import numpy as np
from pymatgen.core import Molecule, Structure
from pymatgen.analysis.molecule_matcher import MoleculeMatcher
from chgnet.model import StructOptimizer

def analyze_molecule(molecule: Molecule, n_candidates: int = 5):
    """
    Performs a full analysis of a molecule, including geometry optimization,
    candidate generation, and uniqueness identification.

    Args:
        molecule: The initial Molecule object to analyze.
        n_candidates: The number of perturbed candidate structures to generate.
    """
    print(f"--- Starting analysis for {molecule.composition.reduced_formula} ---")

    # Convert the Molecule to a Structure for optimization
    lattice = np.eye(3) * 10  # 10x10x10 Angstrom box
    initial_struct = Structure(lattice, molecule.species, [coords for coords in molecule.cart_coords], coords_are_cartesian=True)

    # Optimize the geometry
    relaxer = StructOptimizer()
    result = relaxer.relax(initial_struct)
    optimized_struct = result["final_structure"]
    optimized_mol = Molecule(optimized_struct.species, optimized_struct.cart_coords)

    print(f"Initial energy: {result['trajectory'].energies[0]}")
    print(f"Optimized energy: {result['trajectory'].energies[-1]}")


    # Generate candidate structures
    candidate_structures = [optimized_mol.copy()]
    for _ in range(n_candidates):
        perturbed_coords = optimized_mol.cart_coords + np.random.normal(scale=0.1, size=(len(molecule), 3))
        perturbed_mol = Molecule(molecule.species, perturbed_coords)
        candidate_structures.append(perturbed_mol)

    # Add a rotated version to test the matcher
    theta = np.pi / 4  # 45 degrees
    rotation_matrix = np.array([[np.cos(theta), -np.sin(theta), 0],
                                [np.sin(theta), np.cos(theta), 0],
                                [0, 0, 1]])
    rotated_coords = np.dot(optimized_mol.cart_coords, rotation_matrix)
    rotated_mol = Molecule(molecule.species, rotated_coords)
    candidate_structures.append(rotated_mol)

    # Identify unique structures
    matcher = MoleculeMatcher()
    unique_structures = []
    for mol in candidate_structures:
        is_unique = True
        for unique_mol in unique_structures:
            if matcher.fit(mol, unique_mol):
                is_unique = False
                break
        if is_unique:
            unique_structures.append(mol)

    print(f"\nGenerated {len(candidate_structures)} candidate structures.")
    print(f"Found {len(unique_structures)} unique structures for {molecule.composition.reduced_formula}.")
    print("--------------------------------------------------\n")


# --- Analysis for H2 ---
species_h2 = ["H", "H"]
coords_h2 = [[0, 0, 0], [0.74, 0, 0]]
h2_molecule = Molecule(species_h2, coords_h2)
analyze_molecule(h2_molecule)


# --- Analysis for H2O ---
species_h2o = ["O", "H", "H"]
coords_h2o = [[0, 0, 0], [0.96, 0, 0], [-0.24, 0.93, 0]] # Based on known bond length and angle
h2o_molecule = Molecule(species_h2o, coords_h2o)
analyze_molecule(h2o_molecule)
