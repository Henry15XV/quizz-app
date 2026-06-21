#!/usr/bin/env python3
"""
PHYSICS 102 - ELECTROSTATICS CBT (Computer-Based Test)
100 Complex Questions with Explanations
"""

import random
import time
import os

class PhysicsCBT:
    def __init__(self):
        self.questions = []
        self.score = 0
        self.total_answered = 0
        self.wrong_answers = []
        self.current_question = 0
        self.shuffle_questions = True
        self.load_questions()

    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self, title="PHYSICS 102 CBT"):
        """Print a formatted header"""
        print("=" * 70)
        print(f"  {title:^66}")
        print("=" * 70)

    def print_separator(self):
        """Print a separator line"""
        print("-" * 70)

    def load_questions(self):
        """Load all 100 questions"""
        self.questions = [
            {
                "id": 1,
                "question": "Three charges q1 = +2μC, q2 = -3μC, and q3 = +4μC are placed at the vertices of an equilateral triangle of side 10 cm. What is the approximate magnitude of the net force on q1?",
                "options": ["5.4 N", "7.2 N", "10.95 N", "12.6 N"],
                "answer": 2,  # Index of correct answer (0-based)
                "explanation": "F12 = 5.4 N (attractive), F13 = 7.2 N (repulsive). Using vector addition with 60° angle: F_net = √(5.4² + 7.2² + 2×5.4×7.2×cos60°) = √119.88 ≈ 10.95 N. This uses the superposition principle."
            },
            {
                "id": 2,
                "question": "Two identical conducting spheres A(+6μC) and B(-2μC) touch and separate to 20 cm. What is the new force between them?",
                "options": ["0.45 N", "0.9 N", "1.8 N", "3.6 N"],
                "answer": 1,
                "explanation": "Total charge = 4μC, each gets 2μC. F = kq²/r² = (9×10⁹)(2×10⁻⁶)²/(0.2)² = 0.9 N (repulsive). Conducting spheres share charge equally."
            },
            {
                "id": 3,
                "question": "Four charges +q, +q, -q, -q are at square corners. What is the force on +Q at the center?",
                "options": ["4kqQ/a²", "2kqQ/a²", "kqQ/a²", "0"],
                "answer": 3,
                "explanation": "By symmetry, forces from opposite charges cancel pairwise. The square arrangement with alternating charges creates perfect symmetry. Net force = 0."
            },
            {
                "id": 4,
                "question": "In a hydrogen atom (r = 5.3×10⁻¹¹ m), what is the approximate ratio F_electric/F_gravitational?",
                "options": ["10²⁰", "10³⁰", "2.3×10³⁹", "10⁵⁰"],
                "answer": 2,
                "explanation": "F_e = ke²/r² = 8.2×10⁻⁸ N. F_g = Gm_pm_e/r² = 3.6×10⁻⁴⁷ N. Ratio = 2.3×10³⁹. Electrostatic force is enormously stronger than gravity."
            },
            {
                "id": 5,
                "question": "Charges +4μC and -9μC are 10 cm apart. Where should a third charge be for zero net force?",
                "options": ["Between them, 4cm from +4μC", "Outside, 20cm from +4μC", "Outside, 30cm from -9μC", "At the midpoint"],
                "answer": 1,
                "explanation": "Must be outside, on side of smaller charge (+4μC). Solve 4/x² = 9/(x+0.1)² → x = 0.2m = 20cm from +4μC. Zero force requires equal/opposite forces, only possible outside the pair."
            },
            {
                "id": 6,
                "question": "Charge Q divided into q and (Q-q). What ratio q/(Q-q) gives maximum repulsion at fixed distance?",
                "options": ["1:2", "1:1", "2:1", "1:3"],
                "answer": 1,
                "explanation": "F = kq(Q-q)/r². dF/dq = 0 → Q - 2q = 0 → q = Q/2. Ratio = 1:1. The product q(Q-q) is maximized when q = Q/2 by AM-GM inequality."
            },
            {
                "id": 7,
                "question": "Charges +2μC at x=0, -3μC at x=10cm, +5μC at x=20cm. What is the net force on -3μC?",
                "options": ["5.4 N left", "8.1 N right", "13.5 N right", "8.1 N left"],
                "answer": 1,
                "explanation": "F from +2μC = 5.4 N left. F from +5μC = 13.5 N right. Net = 13.5 - 5.4 = 8.1 N right. The -3μC charge is attracted to both positive charges."
            },
            {
                "id": 8,
                "question": "Two 10g spheres on 50cm threads repel to 10cm separation. What is the charge on each sphere?",
                "options": ["0.05 μC", "0.105 μC", "0.21 μC", "0.5 μC"],
                "answer": 1,
                "explanation": "tan θ = 5/√(2500-25) = 0.1005. F_e = mg tan θ = 9.85×10⁻³ N. q² = F_e d²/k = 1.094×10⁻¹⁴ → q ≈ 0.105 μC. Classic Coulomb experiment balancing electrostatic repulsion with tension."
            },
            {
                "id": 9,
                "question": "Charges +8μC at x=0 and -2μC at x=6cm. Where is E=0 on the x-axis?",
                "options": ["x = 3cm", "x = -6cm", "x = -12cm", "x = 12cm"],
                "answer": 2,
                "explanation": "Must be outside, on side of smaller charge. Solve 8/x² = 2/(6-x)² → x = -12cm. E=0 where fields are equal and opposite, outside the pair on the smaller charge side."
            },
            {
                "id": 10,
                "question": "Charge q at center of cube. What is the flux through one face?",
                "options": ["q/ε₀", "q/(6ε₀)", "q/(4ε₀)", "0"],
                "answer": 1,
                "explanation": "Total flux = q/ε₀ by Gauss's law. By symmetry, 6 equal faces. Flux per face = q/(6ε₀). The charge at center ensures equal flux through all faces."
            },
            {
                "id": 11,
                "question": "Charges +q at (0,0) and -q at (a,0). What is the force on +Q at (a/2, a√3/2)?",
                "options": ["kqQ/a² in +x", "kqQ/a² in +y", "2kqQ/a² in +x", "0"],
                "answer": 0,
                "explanation": "Forms equilateral triangle. F1 = F2 = kqQ/a². By symmetry, y-components cancel, x-components add. F_net = kqQ/a² in +x direction."
            },
            {
                "id": 12,
                "question": "Triangle with +q, +q, -2q at vertices (side a). What is the force on -2q?",
                "options": ["2kq²/a² up", "2√3kq²/a² down", "4kq²/a² down", "0"],
                "answer": 1,
                "explanation": "F1 = F2 = 2kq²/a². x-components cancel, y-components add: F_net = 2 × (2kq²/a²) × cos30° = 2√3kq²/a² downward."
            },
            {
                "id": 13,
                "question": "Charges +3μC and -5μC in medium (εᵣ=5), separated by 15cm. What is the force?",
                "options": ["0.6 N", "1.2 N", "6 N", "12 N"],
                "answer": 1,
                "explanation": "F = (k/εᵣ)|q1q2|/r² = (9×10⁹/5)(15×10⁻¹²)/0.0225 = 1.2 N (attractive). Dielectric reduces force by εᵣ due to polarization shielding."
            },
            {
                "id": 14,
                "question": "Charge Q on ring (radius R), charge q at center. If q is displaced slightly along axis, what is the restoring force for x << R?",
                "options": ["kQqx/R³", "kQq/R²", "kQqx²/R³", "0"],
                "answer": 0,
                "explanation": "F = kQqx/(R²+x²)^(3/2) ≈ kQqx/R³ for x<<R. This is a linear restoring force, leading to simple harmonic motion."
            },
            {
                "id": 15,
                "question": "Two charges q at distance d. What -Q at midpoint gives equilibrium?",
                "options": ["Q = q/2", "Q = q/4", "Q = q", "Q = 2q"],
                "answer": 1,
                "explanation": "For equilibrium of left q: kq²/d² = kqQ/(d/2)² = 4kqQ/d² → q = 4Q → Q = q/4. All three must be in equilibrium."
            },
            {
                "id": 16,
                "question": "What is the electric field on the axis of a charged ring (radius R, charge Q) at distance x?",
                "options": ["kQx/(R²+x²)", "kQx/(R²+x²)^(3/2)", "kQ/(R²+x²)", "kQx²/(R²+x²)^(3/2)"],
                "answer": 1,
                "explanation": "E = kQx/(R²+x²)^(3/2). Symmetry cancels perpendicular components. At x=0, E=0; for x>>R, E≈kQ/x²."
            },
            {
                "id": 17,
                "question": "Disk (radius R, density σ). What is E on axis at distance x?",
                "options": ["σ/(2ε₀)", "(σ/2ε₀)[1 - x/√(R²+x²)]", "σx/(2ε₀√(R²+x²))", "σR²/(2ε₀(R²+x²))"],
                "answer": 1,
                "explanation": "E = (σ/2ε₀)[1 - x/√(R²+x²)]. Built from concentric rings. For R→∞, E→σ/2ε₀ (infinite plane)."
            },
            {
                "id": 18,
                "question": "Infinite line charge λ=4μC/m at x=3m. What is E at (5,2,0)?",
                "options": ["1.8×10⁴ N/C", "3.6×10⁴ N/C", "7.2×10⁴ N/C", "0"],
                "answer": 1,
                "explanation": "Perpendicular distance = 2m. E = λ/(2πε₀r) = (4×10⁻⁶)/(2π×8.85×10⁻¹²×2) ≈ 3.6×10⁴ N/C in +x direction."
            },
            {
                "id": 19,
                "question": "Two infinite parallel sheets with +σ and -σ. What is E between them?",
                "options": ["0", "σ/(2ε₀)", "σ/ε₀", "2σ/ε₀"],
                "answer": 2,
                "explanation": "Between sheets: E = σ/(2ε₀) + σ/(2ε₀) = σ/ε₀. Outside: fields cancel. Fields reinforce between opposite sheets."
            },
            {
                "id": 20,
                "question": "Uniform sphere (radius R, density ρ). What is E inside at r < R?",
                "options": ["kQ/r²", "ρR³/(3ε₀r²)", "ρr/(3ε₀)", "0"],
                "answer": 2,
                "explanation": "E = ρr/(3ε₀) inside. Only enclosed charge contributes, giving linear dependence on r. Outside: E = kQ/r²."
            },
            {
                "id": 21,
                "question": "Spherical shell (radius R, density σ). What is E inside (r < R)?",
                "options": ["kQ/r²", "σ/ε₀", "0", "σ/(2ε₀)"],
                "answer": 2,
                "explanation": "E = 0 inside shell (Gauss's law, no enclosed charge). Classic electrostatic shielding example."
            },
            {
                "id": 22,
                "question": "Dipole p=2×10⁻⁸ C·m in E=3×10⁴ N/C at 30°. What is the torque?",
                "options": ["1.5×10⁻⁴ N·m", "3×10⁻⁴ N·m", "6×10⁻⁴ N·m", "0"],
                "answer": 1,
                "explanation": "τ = pE sin30° = (2×10⁻⁸)(3×10⁴)(0.5) = 3×10⁻⁴ N·m. Torque tends to align p with E."
            },
            {
                "id": 23,
                "question": "What is E at center of uniformly charged semicircular arc (radius R, charge Q)?",
                "options": ["kQ/R²", "2kQ/(πR²)", "kQ/(πR²)", "0"],
                "answer": 1,
                "explanation": "E = 2kQ/(πR²). Symmetry: x-components cancel, y-components add. Directed toward center, perpendicular to diameter."
            },
            {
                "id": 24,
                "question": "Charge Q on rod (length L). What is E on perpendicular bisector at distance y?",
                "options": ["kQ/y²", "kQ/[y√(L²/4+y²)]", "kQ/(yL)", "kQy/(L²+y²)^(3/2)"],
                "answer": 1,
                "explanation": "E = kQ/[y√(L²/4+y²)]. Integration over rod with symmetry. For L→∞, reduces to infinite line result."
            },
            {
                "id": 25,
                "question": "Concentric shells (radii R1<R2, charges Q1,Q2). What is E for R1 < r < R2?",
                "options": ["0", "kQ1/r²", "k(Q1+Q2)/r²", "kQ2/r²"],
                "answer": 1,
                "explanation": "E = kQ1/r². Only inner shell enclosed. Outer shell doesn't affect field inside it (Gauss's law)."
            },
            {
                "id": 26,
                "question": "Point charge +q at distance d from infinite grounded conducting plane. What is the force?",
                "options": ["kq²/d²", "kq²/(2d²)", "kq²/(4d²)", "0"],
                "answer": 2,
                "explanation": "F = kq²/(4d²) = q²/(16πε₀d²). Image charge -q at distance d behind plane. Attractive, toward plane."
            },
            {
                "id": 27,
                "question": "What is E at center of cube with charge Q at one corner?",
                "options": ["kQ/a²", "4kQ/(3a²)", "kQ/(3a²)", "0"],
                "answer": 1,
                "explanation": "E = 4kQ/(3a²). Distance corner to center = a√3/2. Directed along body diagonal away from charge."
            },
            {
                "id": 28,
                "question": "Cylinder (radius R, length L, density ρ). What is E on axis at z > L/2?",
                "options": ["ρL/(2ε₀)", "(ρ/2ε₀)[L - √(R²+(z-L/2)²) + √(R²+(z+L/2)²)]", "ρπR²L/(4πε₀z²)", "ρR²/(2ε₀z)"],
                "answer": 1,
                "explanation": "Built from disks. Integral accounts for finite extent. For z>>L,R: E ≈ Q/(4πε₀z²)."
            },
            {
                "id": 29,
                "question": "Field E⃗=(2xî+3y²ĵ). What is charge density at (1,2,0)?",
                "options": ["2ε₀", "8ε₀", "14ε₀", "0"],
                "answer": 2,
                "explanation": "∇·E = ∂Eₓ/∂x + ∂Eᵧ/∂y = 2 + 6y = 2 + 12 = 14. ρ = ε₀(∇·E) = 14ε₀. Gauss's law differential form."
            },
            {
                "id": 30,
                "question": "Dipole p in non-uniform field E=axî. What is force if p along x?",
                "options": ["0", "pa", "2pa", "p/a"],
                "answer": 1,
                "explanation": "F = (p·∇)E = p(∂E/∂x) = pa. In non-uniform field, dipole experiences net force proportional to gradient."
            },
            {
                "id": 31,
                "question": "Charge q at center of Gaussian sphere (radius R). If radius doubled, what happens to flux?",
                "options": ["Doubles", "Halves", "Unchanged", "Becomes zero"],
                "answer": 2,
                "explanation": "Flux = q/ε₀, unchanged (independent of radius). Field becomes 1/4 (inverse-square law)."
            },
            {
                "id": 32,
                "question": "Cube (side 2m) with E⃗=(3x²î+2yĵ+z²k̂). What is enclosed charge?",
                "options": ["0.354 nC", "0.708 nC", "1.416 nC", "7.08 nC"],
                "answer": 1,
                "explanation": "Flux total = 48+16+16 = 80 N·m²/C. Q = ε₀Φ = 8.85×10⁻¹² × 80 ≈ 0.708 nC. Only perpendicular faces contribute."
            },
            {
                "id": 33,
                "question": "Coaxial cable (radii a,b, densities +λ,-λ). What is E for a < r < b?",
                "options": ["0", "λ/(2πε₀r)", "λ/(2πε₀r²)", "λ/(πε₀r)"],
                "answer": 1,
                "explanation": "E = λ/(2πε₀r). Cylindrical symmetry + Gauss's law. Outer conductor shields exterior (E=0 for r>b)."
            },
            {
                "id": 34,
                "question": "Sphere (radius R, ρ=ρ₀(1-r/R)). What is total charge?",
                "options": ["πρ₀R³/2", "πρ₀R³/3", "4πρ₀R³/3", "πρ₀R³/6"],
                "answer": 1,
                "explanation": "Q = 4πρ₀∫₀ᴿ(r²-r³/R)dr = 4πρ₀[R³/3-R³/4] = πρ₀R³/3. Non-uniform density requires integration."
            },
            {
                "id": 35,
                "question": "Conducting sphere (radius R) with cavity (radius R/2), point charge q at cavity center. What is E in conductor?",
                "options": ["kq/r²", "0", "kq/R²", "ρr/(3ε₀)"],
                "answer": 1,
                "explanation": "E = 0 in conductor. Cavity wall has -q induced, outer surface +q. Conductor shields cavity."
            },
            {
                "id": 36,
                "question": "Infinite slab (thickness d, density ρ). What is E inside at distance x from center?",
                "options": ["ρd/(2ε₀)", "ρx/ε₀", "ρd/ε₀", "0"],
                "answer": 1,
                "explanation": "E = ρx/ε₀ (linear, zero at center). Outside: E = ρd/(2ε₀) constant. Planar symmetry with pillbox."
            },
            {
                "id": 37,
                "question": "Point charge q at distance a from grounded conducting sphere (radius R, a>R). What is induced charge?",
                "options": ["-q", "-qR/a", "-qR²/a", "-qR/a²"],
                "answer": 1,
                "explanation": "Q_induced = -qR/a. Image charge q' = -qR/a at b = R²/a. Total induced equals image charge magnitude."
            },
            {
                "id": 38,
                "question": "Cylindrical shell (inner a, outer b, density ρ). What is E for r > b?",
                "options": ["0", "ρ(b²-a²)/(2ε₀r)", "ρ(b²-a²)/(ε₀r)", "ρb²/(2ε₀r)"],
                "answer": 1,
                "explanation": "E = ρ(b²-a²)/(2ε₀r). Total enclosed charge per length = ρπ(b²-a²). Cylindrical symmetry."
            },
            {
                "id": 39,
                "question": "Spherical shell (inner R1, outer R2, density ρ). What is E for R1 < r < R2?",
                "options": ["0", "ρ(r³-R1³)/(3ε₀r²)", "ρ(r³-R1³)/(3ε₀r)", "ρr/(3ε₀)"],
                "answer": 1,
                "explanation": "E = ρ(r³-R1³)/(3ε₀r²). Only charge interior to r contributes. Finite thickness shell."
            },
            {
                "id": 40,
                "question": "Uniform field E enters cube face at 30°, exits opposite at 60°. If entrance flux is Φ, what is exit flux?",
                "options": ["Φ/2", "Φ", "2Φ", "Φ√3"],
                "answer": 1,
                "explanation": "Φ_exit = Φ (same magnitude). In uniform field with no enclosed charge, field lines entering must exit equally."
            },
            {
                "id": 41,
                "question": "Hemisphere (radius R) in uniform field E perpendicular to flat face. What is flux through curved surface?",
                "options": ["0", "EπR²/2", "EπR²", "2EπR²"],
                "answer": 2,
                "explanation": "Φ_curved = +EπR². Total flux = 0 (no enclosed charge), flat face has -EπR²."
            },
            {
                "id": 42,
                "question": "Charge q at center of dielectric shell (εᵣ). What is D in the dielectric?",
                "options": ["q/(4πε₀εᵣr²)", "q/(4πr²)", "ε₀(εᵣ-1)q/(4πr²)", "0"],
                "answer": 1,
                "explanation": "D = q/(4πr²). D depends only on free charges (Gauss's law for D). E = D/(ε₀εᵣ)."
            },
            {
                "id": 43,
                "question": "Two parallel plates with +σ and +2σ. What is E between them?",
                "options": ["3σ/(2ε₀)", "σ/(2ε₀)", "σ/ε₀", "0"],
                "answer": 1,
                "explanation": "E = 2σ/(2ε₀) - σ/(2ε₀) = σ/(2ε₀). Fields partially cancel between plates. Both point away from positive plates."
            },
            {
                "id": 44,
                "question": "Sphere (radius R, ρ=ρ₀r/R). What is E at r=R?",
                "options": ["ρ₀R/(3ε₀)", "ρ₀R/(4ε₀)", "ρ₀R/(2ε₀)", "ρ₀R/ε₀"],
                "answer": 1,
                "explanation": "Q = πρ₀R³. E = kQ/R² = ρ₀R/(4ε₀). Density increases linearly with r."
            },
            {
                "id": 45,
                "question": "Cylindrical capacitor (radii a,b, length L, inner charge +λ). What is energy per unit length?",
                "options": ["λ²/(4πε₀)", "(λ²/4πε₀)ln(b/a)", "λ²ln(b/a)/(2πε₀)", "λ²/(2πε₀)"],
                "answer": 1,
                "explanation": "U/L = (λ²/4πε₀)ln(b/a). Integrate energy density over volume between cylinders."
            },
            {
                "id": 46,
                "question": "Charge q=2μC moved from infinity to P (10cm from Q=5μC). What is work done?",
                "options": ["0.09 J", "0.45 J", "0.9 J", "9 J"],
                "answer": 2,
                "explanation": "V = kQ/r = 4.5×10⁵ V. W = qV = 0.9 J. Work = charge × potential difference. From infinity (V=0)."
            },
            {
                "id": 47,
                "question": "Charges +3μC and -5μC at 20cm. How many points have V=0 on the line joining them?",
                "options": ["0", "1", "2", "3"],
                "answer": 2,
                "explanation": "Two points: between them (7.5cm from +3μC) and outside on +3μC side (30cm from +3μC). V is scalar, cancels where magnitudes equal."
            },
            {
                "id": 48,
                "question": "Dipole p at origin along x-axis. What is potential at (r,θ) in spherical coordinates?",
                "options": ["kp/r²", "kp cosθ/r²", "kp sinθ/r²", "kp cosθ/r"],
                "answer": 1,
                "explanation": "V = kp cosθ/r². θ=0: V=kp/r²; θ=90°: V=0; θ=180°: V=-kp/r². Dipole potential falls as 1/r²."
            },
            {
                "id": 49,
                "question": "Charge Q on ring (radius R). What is potential on axis at distance x?",
                "options": ["kQ/x", "kQ/R", "kQ/√(R²+x²)", "kQx/(R²+x²)^(3/2)"],
                "answer": 2,
                "explanation": "V = kQ/√(R²+x²). All elements at same distance. Scalar potential easier than field calculation."
            },
            {
                "id": 50,
                "question": "Sphere (radius R, surface density σ). What is potential at center?",
                "options": ["σR/(2ε₀)", "σR/ε₀", "σR/(4ε₀)", "0"],
                "answer": 1,
                "explanation": "V = kQ/R = σR/ε₀. At center, all charge at distance R. At 2R: V = σR/(2ε₀)."
            },
            {
                "id": 51,
                "question": "Potential V=3x²y+2yz³. What is E at (1,2,-1)?",
                "options": ["-(12,1,12)", "-(6,1,6)", "(12,1,12)", "(6,4,12)"],
                "answer": 0,
                "explanation": "E = -∇V = -(6xy, 3x²+2z³, 6yz²). At (1,2,-1): E = -(12, 1, 12) N/C. |E| = 17 N/C."
            },
            {
                "id": 52,
                "question": "Charges +q and -q at (0,0) and (d,0). Where is V=0?",
                "options": ["x = d/2 plane", "x = d/4 plane", "y = d/2 plane", "Only at origin"],
                "answer": 0,
                "explanation": "V=0 on perpendicular bisector x = d/2. This is the dipole equatorial plane (zero potential by symmetry)."
            },
            {
                "id": 53,
                "question": "Proton accelerated from rest through 10⁴V. What is final speed?",
                "options": ["~138 km/s", "~1380 km/s", "~13,800 km/s", "~138,000 km/s"],
                "answer": 1,
                "explanation": "(1/2)mv² = qV = 1.6×10⁻¹⁵ J. v = √(2×1.6×10⁻¹⁵/1.67×10⁻²⁷) ≈ 1.38×10⁶ m/s ≈ 1380 km/s."
            },
            {
                "id": 54,
                "question": "Charge Q on spherical shell (radius R). What is potential energy of system?",
                "options": ["kQ²/R", "kQ²/(2R)", "kQ²/(4R)", "0"],
                "answer": 1,
                "explanation": "U = kQ²/(2R) = Q²/(8πε₀R). Work to assemble by bringing elements to potential kQ/R."
            },
            {
                "id": 55,
                "question": "Three charges (+q,+q,-q) at equilateral triangle vertices. What is potential energy?",
                "options": ["kq²/a", "0", "-kq²/a", "-3kq²/a"],
                "answer": 2,
                "explanation": "U = kq²/a - kq²/a - kq²/a = -kq²/a. Two attractive interactions dominate one repulsive."
            },
            {
                "id": 56,
                "question": "Charge q at center of conducting shell (inner R1, outer R2, net charge Q). What is potential at center?",
                "options": ["kq/R1 + kQ/R2", "kq/R1 + k(Q+q)/R2", "kq/(R2-R1)", "k(q+Q)/R2"],
                "answer": 1,
                "explanation": "V = (1/4πε₀)[q/R1 + (Q+q)/R2]. Contributions from central charge, inner induced (-q), and outer surface (Q+q)."
            },
            {
                "id": 57,
                "question": "Potential V=100/r. What is the source charge?",
                "options": ["1.11 nC", "11.1 nC", "111 nC", "1.11 μC"],
                "answer": 1,
                "explanation": "Comparing V=kQ/r: kQ=100 → Q=100/k ≈ 11.1 nC. 1/r potential indicates point charge."
            },
            {
                "id": 58,
                "question": "Charge q=3μC moved from A(20V) to B(80V). What is work by electric field?",
                "options": ["-1.8×10⁻⁴ J", "1.8×10⁻⁴ J", "5.4×10⁻⁴ J", "-5.4×10⁻⁴ J"],
                "answer": 1,
                "explanation": "W_field = qΔV = (3×10⁻⁶)(60) = 1.8×10⁻⁴ J (positive). Field does positive work on positive charge moving to higher potential."
            },
            {
                "id": 59,
                "question": "Dipole p in non-uniform field E=kxî. What is force if p along x?",
                "options": ["0", "pk", "2pk", "p/k"],
                "answer": 1,
                "explanation": "F = (p·∇)E = p(∂E/∂x) = pk. Force proportional to field gradient in non-uniform field."
            },
            {
                "id": 60,
                "question": "Uniform sphere (radius R, density ρ). What is potential at center?",
                "options": ["ρR²/(3ε₀)", "ρR²/(2ε₀)", "ρR²/(6ε₀)", "ρR²/ε₀"],
                "answer": 1,
                "explanation": "V(0) = ρR²/(2ε₀). Integrate E from infinity: outside E∝1/r², inside E∝r."
            },
            {
                "id": 61,
                "question": "Charge q at height h above grounded conducting sphere (radius R). What is the force?",
                "options": ["kq²/h²", "kq²/(h²-R²)", "kq²Rh/(h²-R²)²", "0"],
                "answer": 2,
                "explanation": "F = kq²Rh/(h²-R²)² (attractive). Image method: grounded sphere induces negative charge."
            },
            {
                "id": 62,
                "question": "Concentric spheres (radii a<b, inner charge +Q). What is capacitance?",
                "options": ["4πε₀ab/(b-a)", "4πε₀ab/(b+a)", "4πε₀(a+b)/2", "4πε₀ab"],
                "answer": 0,
                "explanation": "C = 4πε₀ab/(b-a). V = kQ(1/a - 1/b). Capacitance depends only on geometry."
            },
            {
                "id": 63,
                "question": "Charge Q on disk (radius R). What is potential on axis at distance x?",
                "options": ["kQ/x", "kQ/√(R²+x²)", "(Q/2πε₀R²)[√(R²+x²)-x]", "kQx/(R²+x²)^(3/2)"],
                "answer": 2,
                "explanation": "V = (Q/2πε₀R²)[√(R²+x²)-x]. Built from rings. For x>>R: V≈kQ/x."
            },
            {
                "id": 64,
                "question": "Dipole p at distance r from point charge Q, p pointing toward Q. What is force on dipole?",
                "options": ["kQp/r³", "2kQp/r³", "kQp/r²", "0"],
                "answer": 1,
                "explanation": "F = -2kQp/r³ = -Qp/(2πε₀r³). If Q>0: attractive. Dipole force in field gradient."
            },
            {
                "id": 65,
                "question": "Charge q on ring (radius R), charge -q at center. What is potential energy?",
                "options": ["kq²/R", "-kq²/R", "kQq/R", "0"],
                "answer": 1,
                "explanation": "U = (-q) × V_center = (-q) × (kq/R) = -kq²/R. Work to bring -q from infinity in ring's potential."
            },
            {
                "id": 66,
                "question": "Sphere (radius R, ρ=ρ₀(1-r²/R²)). What is total charge?",
                "options": ["πρ₀R³/2", "8πρ₀R³/15", "4πρ₀R³/3", "πρ₀R³"],
                "answer": 1,
                "explanation": "Q = 4πρ₀∫₀ᴿ(r²-r⁴/R²)dr = 4πρ₀[R³/3-R³/5] = 8πρ₀R³/15. Non-uniform density."
            },
            {
                "id": 67,
                "question": "Cylindrical capacitor (radii a,b, length L, dielectric εᵣ). What is capacitance?",
                "options": ["2πε₀L/ln(b/a)", "2πε₀εᵣL/ln(b/a)", "2πε₀εᵣL/(b-a)", "πε₀εᵣL/ln(b/a)"],
                "answer": 1,
                "explanation": "C = 2πε₀εᵣL/ln(b/a). Dielectric increases capacitance by factor εᵣ."
            },
            {
                "id": 68,
                "question": "Point charge q at distance d from grounded conducting plane. What is maximum induced surface charge density?",
                "options": ["-q/(2πd²)", "-qd/(2πd³)", "-q/(4πd²)", "-q/(πd²)"],
                "answer": 0,
                "explanation": "σ(r) = -qd/[2π(r²+d²)^(3/2)]. Maximum at r=0: σ_max = -q/(2πd²). Highest density directly below charge."
            },
            {
                "id": 69,
                "question": "Charge Q at center of cube. What is average field over one face?",
                "options": ["Q/(6ε₀a²)", "Q/(4ε₀a²)", "Q/(2ε₀a²)", "kQ/a²"],
                "answer": 0,
                "explanation": "Average field = flux/area = [Q/(6ε₀)]/a² = Q/(6ε₀a²). Symmetry gives equal flux through all faces."
            },
            {
                "id": 70,
                "question": "Dipole p in uniform field E at angle θ. What is work to rotate from θ=0 to θ=π?",
                "options": ["pE", "2pE", "0", "-2pE"],
                "answer": 1,
                "explanation": "W = ΔU = U(π)-U(0) = pE-(-pE) = 2pE. Work equals change in potential energy."
            },
            {
                "id": 71,
                "question": "Sphere (radius R, density ρ) with cavity (radius R/2, center at R/2 from center). What is field at cavity center?",
                "options": ["0", "ρR/(6ε₀)", "ρR/(3ε₀)", "ρR/(2ε₀)"],
                "answer": 1,
                "explanation": "E = ρR/(6ε₀). Superposition: full sphere minus negative sphere at cavity. Directed toward cavity."
            },
            {
                "id": 72,
                "question": "Charge q at one cube corner. What is potential at opposite corner?",
                "options": ["kq/a", "kq/(a√2)", "kq/(a√3)", "kq/(3a)"],
                "answer": 2,
                "explanation": "V = kq/(a√3). Distance is body diagonal. Potential depends only on distance."
            },
            {
                "id": 73,
                "question": "Capacitor C1 charged to V₀, connected to uncharged C2. What is final voltage?",
                "options": ["V₀", "C1V₀/(C1+C2)", "C2V₀/(C1+C2)", "V₀/2"],
                "answer": 1,
                "explanation": "V = C1V₀/(C1+C2). Charge conserved. Energy lost as heat during redistribution."
            },
            {
                "id": 74,
                "question": "Charge Q on conducting sphere (radius R). What is energy in electric field?",
                "options": ["kQ²/R", "kQ²/(2R)", "kQ²/(4R)", "kQ²/(8R)"],
                "answer": 1,
                "explanation": "U = kQ²/(2R) = Q²/(8πε₀R). Integrate energy density over all space outside sphere."
            },
            {
                "id": 75,
                "question": "Charge q at distance 2R from grounded conducting sphere (radius R). What is image charge?",
                "options": ["-q/2", "-q", "-2q", "-q/4"],
                "answer": 0,
                "explanation": "q' = -qR/d = -q/2 at b = R²/d = R/2. Image method: smaller magnitude, inside sphere."
            },
            {
                "id": 76,
                "question": "Dipole p at center of non-conducting sphere (radius R, uniform density ρ). What is torque?",
                "options": ["pE", "0", "pEsinθ", "pEcosθ"],
                "answer": 1,
                "explanation": "τ = 0. E = 0 at center of spherically symmetric distribution. No torque on dipole."
            },
            {
                "id": 77,
                "question": "Charge Q on ring (radius R). Where on axis is E maximum?",
                "options": ["x = R", "x = R/√2", "x = R/2", "x = 2R"],
                "answer": 1,
                "explanation": "x = R/√2. E=0 at center and infinity, so maximum in between. dE/dx = 0 gives this result."
            },
            {
                "id": 78,
                "question": "Charge q at height h above grounded conducting plane. What is potential energy?",
                "options": ["kq²/(4h)", "-kq²/(4h)", "kq²/h", "-kq²/h"],
                "answer": 1,
                "explanation": "U = -kq²/(4h). Negative (attractive). Decreases as charge approaches plane."
            },
            {
                "id": 79,
                "question": "Sphere (radius R, ρ=A/r). What is E at r=R/2?",
                "options": ["A/(4ε₀)", "A/(2ε₀)", "A/ε₀", "0"],
                "answer": 1,
                "explanation": "E = A/(2ε₀) (constant everywhere inside!). 1/r density gives r² growth in enclosed charge."
            },
            {
                "id": 80,
                "question": "Charge Q at center of regular hexagon with charges q at vertices. What is force on Q?",
                "options": ["6kqQ/a²", "3kqQ/a²", "kqQ/a²", "0"],
                "answer": 3,
                "explanation": "F = 0. Hexagonal symmetry ensures perfect cancellation of all forces on central charge."
            },
            {
                "id": 81,
                "question": "Charge q inside grounded conducting sphere (radius R, at distance a<R). What is image charge?",
                "options": ["-qR/a (outside sphere)", "-qR/a (inside sphere)", "-q", "-qR²/a"],
                "answer": 0,
                "explanation": "q' = -qR/a at b = R²/a > R (outside sphere). Image method works inside too. Force always attractive toward surface."
            },
            {
                "id": 82,
                "question": "Spherical shell (radius R, σ=σ₀cosθ). What is dipole moment?",
                "options": ["0", "4πR³σ₀/3", "4πR²σ₀", "4πR³σ₀"],
                "answer": 1,
                "explanation": "p = 4πR³σ₀/3. cosθ distribution creates pure dipole. Zero net charge, non-zero dipole moment."
            },
            {
                "id": 83,
                "question": "Charge q on disk (radius R). What is field at point on rim?",
                "options": ["Infinite", "σ/(2ε₀)", "Finite, directed toward center", "0"],
                "answer": 2,
                "explanation": "Finite field, directed toward disk center (perpendicular to tangent at rim). Finite disk means non-infinite plane value."
            },
            {
                "id": 84,
                "question": "Charge q at center of cube. What is average potential over surface?",
                "options": ["kq/a", "2kq/(a√3)", "kq/(a√3)", "6kq/a"],
                "answer": 1,
                "explanation": "V_avg ≈ 2kq/(a√3). Mean value theorem for harmonic functions, with geometric correction for cube."
            },
            {
                "id": 85,
                "question": "Two +q charges at (0,0) and (d,0). Charge -Q at (d/2,h). For equilibrium of -Q:",
                "options": ["h = d/2", "h = 0", "h = d", "Any h"],
                "answer": 1,
                "explanation": "h = 0 (on x-axis, midway). x-components cancel at x=d/2. y-components only cancel at h=0."
            },
            {
                "id": 86,
                "question": "Charge Q on spherical shell (radius R). What is electrostatic pressure?",
                "options": ["Q²/(16π²ε₀R⁴)", "Q²/(32π²ε₀R⁴)", "σ²/ε₀", "σ²/(2ε₀)"],
                "answer": 1,
                "explanation": "P = Q²/(32π²ε₀R⁴) = σ²/(2ε₀). Pressure from field of rest of shell acting on surface charge."
            },
            {
                "id": 87,
                "question": "Dipole p near grounded conducting sphere (radius R), p radial at distance d>>R. What is force?",
                "options": ["~1/d³", "~1/d⁵", "~1/d⁷", "0"],
                "answer": 2,
                "explanation": "F ~ 1/d⁷. Induced dipole in sphere interacts with external dipole. Very rapid falloff."
            },
            {
                "id": 88,
                "question": "Charge q at one focus of grounded conducting ellipsoid (nearly spherical). What is approximate force?",
                "options": ["~kq²/a²", "~kq²/(4a²)", "~kq²/R²", "0"],
                "answer": 1,
                "explanation": "F ≈ -kq²/(4a²) with eccentricity corrections. Attractive toward nearest surface."
            },
            {
                "id": 89,
                "question": "Charge Q on ring (radius R). Charge q at z>>R on axis. What is force?",
                "options": ["kQq/z² exactly", "kQq/z² approximately", "kQq/R²", "0"],
                "answer": 1,
                "explanation": "F ≈ kQq/z². Ring appears as point charge at large distances. Multipole expansion gives corrections."
            },
            {
                "id": 90,
                "question": "Uniform sphere (radius R, density ρ). What is binding energy?",
                "options": ["kQ²/R", "(3/5)kQ²/R", "(1/2)kQ²/R", "(2/5)kQ²/R"],
                "answer": 1,
                "explanation": "U = (3/5)kQ²/R = 4πρ²R⁵/(15ε₀). Energy to disassemble = total electrostatic energy."
            },
            {
                "id": 91,
                "question": "Charge q at center of regular tetrahedron with charges Q at vertices. What is potential energy?",
                "options": ["16kQq/(a√6) + 6kQ²/a", "4kQq/a + 6kQ²/a", "kQq/a + 4kQ²/a", "0"],
                "answer": 0,
                "explanation": "U = 16kQq/(a√6) + 6kQ²/a. Includes charge-center and vertex-vertex interactions."
            },
            {
                "id": 92,
                "question": "Charge Q on spherical shell. What is force on area element dA due to rest of shell?",
                "options": ["Q²dA/(16π²ε₀R⁴)", "Q²dA/(32π²ε₀R⁴)", "σdA/ε₀", "0"],
                "answer": 1,
                "explanation": "dF = Q²dA/(32π²ε₀R⁴). Element doesn't exert force on itself. Use E_rest = σ/(2ε₀)."
            },
            {
                "id": 93,
                "question": "Dipole p in non-uniform field E=kx²î. What is force if p along x?",
                "options": ["0", "pk", "2pkx", "pkx"],
                "answer": 2,
                "explanation": "F = (p·∇)E = p(∂E/∂x) = 2pkx. Depends on position. Torque = 0 when aligned."
            },
            {
                "id": 94,
                "question": "Charge Q at center of cube with charges q at corners. Condition for vertex equilibrium:",
                "options": ["Q = q", "Q ≈ -1.9q", "Q = -q", "Q = 8q"],
                "answer": 1,
                "explanation": "Q ≈ -1.9q (negative to attract corner charges against mutual repulsion). Exact condition requires vector sum."
            },
            {
                "id": 95,
                "question": "Charge q on rod (length L). Potential on perpendicular bisector at R>>L:",
                "options": ["kq/R exactly", "kq/R + kqL²/(24R³)", "kqL/R²", "0"],
                "answer": 1,
                "explanation": "V ≈ kq/R + kqL²/(24R³). Point charge + quadrupole correction from multipole expansion."
            },
            {
                "id": 96,
                "question": "Sphere (radius R, ρ=ρ₀ for r<R/2, ρ=0 for R/2<r<R). What is V at center?",
                "options": ["ρ₀R²/(6ε₀)", "ρ₀R²/(8ε₀)", "ρ₀R²/(4ε₀)", "ρ₀R²/(2ε₀)"],
                "answer": 1,
                "explanation": "V(0) = ρ₀R²/(8ε₀). Inner core as uniform sphere, outer shell empty. Continuous field at r=R/2."
            },
            {
                "id": 97,
                "question": "Charge q at distance d from grounded conducting sphere (radius R). What is induced charge?",
                "options": ["-q", "-qR/d", "-qR²/d", "-qR/d²"],
                "answer": 1,
                "explanation": "Q_induced = -qR/d. Total induced charge equals image charge magnitude, less than q."
            },
            {
                "id": 98,
                "question": "Dipole p in uniform field E, rotated 90° and released. What is angular velocity at equilibrium?",
                "options": ["√(pE/I)", "√(2pE/I)", "√(pE/2I)", "0"],
                "answer": 1,
                "explanation": "(1/2)Iω² = pE → ω = √(2pE/I). Conservation of energy: potential energy change to rotational kinetic energy."
            },
            {
                "id": 99,
                "question": "Charge Q on disk (radius R), rotated about axis with angular velocity ω. What is magnetic dipole moment?",
                "options": ["QωR²/2", "QωR²/4", "QωR²", "QωR²/8"],
                "answer": 1,
                "explanation": "μ = QωR²/4. Rotating charge creates current loops. Integrate ring magnetic moments."
            },
            {
                "id": 100,
                "question": "Charge q at center of regular N-gon with charges Q at vertices. Condition for vertex equilibrium:",
                "options": ["q = Q", "q ≈ -QN/(2π)", "q = -Q", "q = NQ"],
                "answer": 1,
                "explanation": "q ≈ -QN/(2π) for large N. Central charge must be negative to balance mutual repulsion of vertices."
            }
        ]

    def display_question(self, question_data, question_number):
        """Display a single question with options"""
        self.clear_screen()
        self.print_header(f"QUESTION {question_number} OF {len(self.questions)}")

        print(f"\n  Score: {self.score}/{self.total_answered}")
        self.print_separator()

        # Display question
        print(f"\n  Q{question_data['id']}: {question_data['question']}\n")

        # Display options
        for i, option in enumerate(question_data['options']):
            print(f"     {chr(65+i)}. {option}")

        print()
        self.print_separator()

    def get_user_answer(self):
        """Get and validate user answer"""
        while True:
            try:
                answer = input("  Your answer (A/B/C/D or Q to quit): ").strip().upper()
                if answer == 'Q':
                    return 'QUIT'
                if answer in ['A', 'B', 'C', 'D']:
                    return ord(answer) - ord('A')  # Convert to 0-based index
                else:
                    print("  Please enter A, B, C, D, or Q")
            except:
                print("  Invalid input. Please try again.")

    def show_result(self, question_data, user_answer, is_correct):
        """Show whether answer was correct or wrong"""
        self.print_separator()

        if is_correct:
            print("  ✅ CORRECT! ✅")
            self.score += 1
        else:
            print("  ❌ WRONG! ❌")
            correct_letter = chr(65 + question_data['answer'])
            print(f"  The correct answer was: {correct_letter}. {question_data['options'][question_data['answer']]}\n")

            # Show explanation for wrong answers
            print("  📚 EXPLANATION:")
            print(f"  {question_data['explanation']}")

            # Store wrong answer for review
            self.wrong_answers.append({
                'id': question_data['id'],
                'question': question_data['question'],
                'your_answer': question_data['options'][user_answer],
                'correct_answer': question_data['options'][question_data['answer']],
                'explanation': question_data['explanation']
            })

        self.total_answered += 1
        self.print_separator()

        # Auto-advance after showing result
        print("\n  Press ENTER to continue to next question...")
        input()

    def show_final_summary(self):
        """Show final test summary"""
        self.clear_screen()
        self.print_header("TEST SUMMARY")

        percentage = (self.score / self.total_answered * 100) if self.total_answered > 0 else 0

        print(f"\n  📊 RESULTS:")
        print(f"  Total Questions: {self.total_answered}")
        print(f"  Correct Answers: {self.score}")
        print(f"  Wrong Answers: {self.total_answered - self.score}")
        print(f"  Percentage: {percentage:.1f}%")

        # Grade
        if percentage >= 90:
            grade = "A+ (EXCELLENT!)"
        elif percentage >= 80:
            grade = "A (VERY GOOD!)"
        elif percentage >= 70:
            grade = "B (GOOD)"
        elif percentage >= 60:
            grade = "C (AVERAGE)"
        elif percentage >= 50:
            grade = "D (PASS)"
        else:
            grade = "F (NEEDS IMPROVEMENT)"

        print(f"  Grade: {grade}")

        # Show wrong answers review
        if self.wrong_answers:
            print(f"\n  📋 WRONG ANSWERS REVIEW ({len(self.wrong_answers)} questions):")
            self.print_separator()

            for i, wrong in enumerate(self.wrong_answers, 1):
                print(f"\n  {i}. Question {wrong['id']}:")
                print(f"     Q: {wrong['question'][:80]}...")
                print(f"     Your answer: {wrong['your_answer']}")
                print(f"     Correct answer: {wrong['correct_answer']}")
                print(f"     💡 {wrong['explanation']}")
                self.print_separator()
        else:
            print("\n  🎉 PERFECT SCORE! No wrong answers to review!")

        print(f"\n  Thank you for taking the Physics 102 CBT!")
        print("=" * 70)

    def show_welcome(self):
        """Show welcome screen"""
        self.clear_screen()
        self.print_header("WELCOME TO PHYSICS 102 CBT")

        print("""
  📚 SUBJECT: Electrostatics
  📝 TOTAL QUESTIONS: 100
  ⏱️  TIME: No time limit

  INSTRUCTIONS:
  1. Read each question carefully
  2. Select your answer (A, B, C, or D)
  3. Press ENTER to submit
  4. If wrong, explanation will be shown
  5. Press ENTER to continue to next question
  6. At the end, a summary will be displayed

  Press ENTER to start the test...
        """)
        input()

    def ask_shuffle(self):
        """Ask if user wants to shuffle questions"""
        self.clear_screen()
        self.print_header("TEST OPTIONS")

        print("\n  Do you want to shuffle the questions?")
        print("  1. Yes (random order)")
        print("  2. No (sequential order)")
        print()

        while True:
            choice = input("  Your choice (1/2): ").strip()
            if choice == '1':
                self.shuffle_questions = True
                return
            elif choice == '2':
                self.shuffle_questions = False
                return
            else:
                print("  Please enter 1 or 2")

    def run(self):
        """Main test loop"""
        self.show_welcome()
        self.ask_shuffle()

        # Prepare questions
        questions_to_ask = self.questions.copy()
        if self.shuffle_questions:
            random.shuffle(questions_to_ask)

        # Run through questions
        for i, question in enumerate(questions_to_ask, 1):
            self.display_question(question, i)

            user_answer = self.get_user_answer()

            if user_answer == 'QUIT':
                print("\n  Test aborted. Showing summary...")
                time.sleep(1)
                break

            is_correct = (user_answer == question['answer'])
            self.show_result(question, user_answer, is_correct)

        # Show final summary
        self.show_final_summary()

        # Ask if user wants to restart
        print("\n  Do you want to take the test again? (Y/N): ")
        restart = input().strip().upper()
        if restart == 'Y':
            self.__init__()
            self.run()


def main():
    """Entry point"""
    try:
        cbt = PhysicsCBT()
        cbt.run()
    except KeyboardInterrupt:
        print("\n\n  Test interrupted. Goodbye!")
    except Exception as e:
        print(f"\n  An error occurred: {e}")
        print("  Please try again.")


if __name__ == "__main__":
    main()
