
import numpy as np
from pymatgen.core import Molecule, Structure, Lattice
from pymatgen.analysis.structure_matcher import StructureMatcher
from chgnet.model import CHGNet
from chgnet.model.dynamics import StructOptimizer

def analyze_benzene_li_sites():
    """
    Analyzes the unique structures of Li+ ion binding to a benzene molecule.
    """
    print("Starting analysis for Benzene (C6H6) + Li+...")

    # 1. Create an initial benzene molecule
    species = ['C'] * 6 + ['H'] * 6
    coords = []
    r_c = 1.40  # C-C bond length
    r_h = 1.09  # C-H bond length
    for i in range(6):
        angle = np.deg2rad(60 * i)
        coords.append([r_c * np.cos(angle), r_c * np.sin(angle), 0])
    for i in range(6):
        angle = np.deg2rad(60 * i)
        coords.append([(r_c + r_h) * np.cos(angle), (r_c + r_h) * np.sin(angle), 0])
    initial_benzene = Molecule(species, coords)
    print("Initial benzene molecule created.")

    # 2. Optimize the geometry with CHGNet
    # Convert Molecule to Structure in a large vacuum box for CHGNetRelaxer
    box_size = 20
    lattice = Lattice.cubic(box_size)

    # Manually center the molecule in the box
    coords = initial_benzene.cart_coords
    centroid = np.mean(coords, axis=0)
    centered_coords = coords - centroid + box_size / 2.0

    structure = Structure(lattice, initial_benzene.species, centered_coords, coords_are_cartesian=True)

    print("Loading pre-trained CHGNet model...")
    relaxer = StructOptimizer(use_device="cpu") # Specify CPU to avoid potential CUDA issues

    print("Relaxing the benzene structure... (This may take a few minutes)")
    try:
        relaxed_structure_dict = relaxer.relax(structure)
        relaxed_structure = relaxed_structure_dict['final_structure']

        # Extract the optimized molecule by creating a new Molecule object
        optimized_benzene = Molecule(relaxed_structure.species, relaxed_structure.cart_coords)
        print("Benzene structure optimized successfully.")
    except Exception as e:
        print(f"Error during relaxation: {e}")
        print("Using initial structure for the rest of the analysis.")
        optimized_benzene = initial_benzene

    # 3. Find Li+ binding sites and generate structures
    carbon_coords = [site.coords for site in optimized_benzene if site.specie.symbol == 'C']
    centroid = np.mean(carbon_coords, axis=0)

    li_benzene_mols = []
    # Generate structures with Li+ at different distances above the ring center
    for distance in [1.5, 2.0, 2.5, 3.0]:
        li_coords = centroid + np.array([0, 0, distance])
        new_mol = optimized_benzene.copy()
        new_mol.append("Li", li_coords)
        li_benzene_mols.append(new_mol)

    # Add another structure slightly off-center to test the matcher
    li_coords_off_center = centroid + np.array([0.5, 0, 2.0])
    off_center_mol = optimized_benzene.copy()
    off_center_mol.append("Li", li_coords_off_center)
    li_benzene_mols.append(off_center_mol)

    # Add a rotated version of the first structure
    rotated_mol = li_benzene_mols[0].copy()
    # Manually perform rotation around the centroid
    rotated_mol.translate_sites(vector=-centroid)
    rotated_mol.rotate_sites(theta=np.pi/3, axis=[0, 0, 1])
    rotated_mol.translate_sites(vector=centroid)
    li_benzene_mols.append(rotated_mol)

    print(f"Generated {len(li_benzene_mols)} candidate Li-Benzene structures.")

    # 4. Use StructureMatcher to find unique structures
    matcher = StructureMatcher(ltol=0.2, stol=0.8, angle_tol=10)
    unique_structures = []

    if not li_benzene_mols:
        print("No candidate molecules were generated.")
        return

    # Convert molecules to structures in a vacuum box for comparison
    candidate_structures = []
    for mol in li_benzene_mols:
        s = Structure(Lattice.cubic(20), mol.species, mol.cart_coords, coords_are_cartesian=True)
        candidate_structures.append(s)

    if not candidate_structures:
        print("No candidate structures were generated.")
        return

    # Group similar structures
    groups = matcher.group_structures(candidate_structures)
    unique_structures = [group[0] for group in groups]

    print("\\n--- Results ---")
    print(f"Found {len(unique_structures)} unique structures for Li-Benzene.")
    print("-----------------")

def analyze_water_li_sites():
    """
    Analyzes the unique structures of Li+ ion binding to a water molecule.
    """
    print("\nStarting analysis for Water (H2O) + Li+...")

    # 1. Create an initial water molecule
    # H-O-H angle approx 104.5 degrees, O-H bond length approx 0.96 A
    angle = np.deg2rad(104.5 / 2)
    r_oh = 0.96
    species = ['O', 'H', 'H']
    coords = [
        [0, 0, 0],
        [r_oh * np.sin(angle), 0, r_oh * np.cos(angle)],
        [-r_oh * np.sin(angle), 0, r_oh * np.cos(angle)]
    ]
    initial_water = Molecule(species, coords)
    print("Initial water molecule created.")

    # 2. Optimize the geometry with CHGNet
    box_size = 20
    lattice = Lattice.cubic(box_size)

    coords = initial_water.cart_coords
    centroid = np.mean(coords, axis=0)
    centered_coords = coords - centroid + box_size / 2.0
    structure = Structure(lattice, initial_water.species, centered_coords, coords_are_cartesian=True)

    print("Loading pre-trained CHGNet model...")
    relaxer = StructOptimizer(use_device="cpu")

    print("Relaxing the water structure...")
    try:
        relaxed_structure_dict = relaxer.relax(structure)
        relaxed_structure = relaxed_structure_dict['final_structure']
        optimized_water = Molecule(relaxed_structure.species, relaxed_structure.cart_coords)
        print("Water structure optimized successfully.")
    except Exception as e:
        print(f"Error during relaxation: {e}")
        print("Using initial structure for the rest of the analysis.")
        optimized_water = initial_water

    # 3. Find Li+ binding sites and generate structures
    oxygen_coord = [site.coords for site in optimized_water if site.specie.symbol == 'O'][0]

    li_water_mols = []
    # Generate structures with Li+ at different distances from the Oxygen
    for distance in [1.5, 2.0, 2.5]:
        # Place Li+ along the y-axis, perpendicular to the molecule plane
        li_coords = oxygen_coord + np.array([0, distance, 0])
        new_mol = optimized_water.copy()
        new_mol.append("Li", li_coords)
        li_water_mols.append(new_mol)

        # Place Li+ along the z-axis, in the molecule plane (bisector)
        li_coords_in_plane = oxygen_coord - np.array([0, 0, distance])
        new_mol_in_plane = optimized_water.copy()
        new_mol_in_plane.append("Li", li_coords_in_plane)
        li_water_mols.append(new_mol_in_plane)

    print(f"Generated {len(li_water_mols)} candidate Li-Water structures.")

    # 4. Use StructureMatcher to find unique structures
    matcher = StructureMatcher(ltol=0.2, stol=0.8, angle_tol=10)

    candidate_structures = []
    for mol in li_water_mols:
        s = Structure(Lattice.cubic(20), mol.species, mol.cart_coords, coords_are_cartesian=True)
        candidate_structures.append(s)

    if not candidate_structures:
        print("No candidate structures were generated.")
        return

    groups = matcher.group_structures(candidate_structures)
    unique_structures = [group[0] for group in groups]

    print("\n--- Results ---")
    print(f"Found {len(unique_structures)} unique structures for Li-Water.")
    print("-----------------")


if __name__ == "__main__":
    analyze_benzene_li_sites()
    analyze_water_li_sites()
