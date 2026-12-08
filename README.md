# PyroFute (Star Citizen 4.10.13✅)
A command-line interface (CLI) tool that calculates the shortest route between primary locations in the **Pyro** system of *Star Citizen*.

> **Reference:** This project uses **[Star-Citizen-Pyro-Router](https://github.com/TechnoTroglodtye/Star-Citizen-Pyro-Router)** by **TechnoTroglodtye** as its basis. `PyroFute` is a simplified version of that project. It keeps only the essential features for quick route calculations during gameplay.

---

## Objective
The Pyro system covers a large area, and Quantum fuel is limited. When you have multiple missions or deliveries, it is difficult to find the best jump sequence manually.

**PyroFute** solves this problem. It calculates the **shortest route** between a departure location, an arrival location, and intermediate waypoints. The script uses the exact 3D coordinates of the primary locations in Pyro.

### Features
*   **27 primary locations:** Includes surface outposts (`◐`), space stations (`◆`), and loading docks (`◩`).
*   **Partial text matching:** Type only the first letters of a location name to select it (for example, type `check` to select `Checkmate - ◆◩`).
*   **Gigameter (Gm) output:** Shows the distance for each jump and the total route distance.
*   **No external dependencies:** Uses only the standard Python library.

### Performance Note ⚠️
* **Warning:** This script checks all possible route combinations (`O(n!)` factorial complexity). Calculations are instantaneous up to **8 or 9 waypoints**, but take much longer with 10 or more.
* **Recommendation:** Limit your selection to **9 waypoints maximum** per calculation, or divide long routes into two separate segments.
---

## Prerequisites and Installation
### Prerequisites
*   **Python 3.12** or later.

### Installation
1.  Open the `pyro-fute.py` file in this repository.
2.  Click the **Download raw file** button (at the top right of the file view) to save `pyro-fute.py` to your computer.

---

## Operation
1.  Go to the folder that contains `pyro-fute.py`.
2.  Right-click `pyro-fute.py` and select **Open with** > **Python** (or double-click the file if `.py` files are associated with Python).
3.  The program displays the available locations and prompts for your departure point:

```text
================================
PyroFute ==============================================
======================================================================================================
◐ -> Surface | ◆ -> Space station | ◩ -> Loading dock
======================================================================================================
• Ashland - ◐                     • Jackson's Swap - ◐              • Rustville - ◐                   
• Bueno Ravine - ◐                • Last Landings - ◐               • Sacren's Plot - ◐               
• Canard View - ◐                 • Megumi - ◆◩                     • Scarper's Turn - ◐              
• Chawla's Beach - ◐              • Nyx Gateway - ◆◩                • Seer's Canyon - ◐               
• Checkmate - ◆◩                 • Orbituary - ◆◩                 • Shepherd's Rest - ◐             
• Dudley & Daughters - ◆          • Patch City - ◆                  • Stanton Gateway - ◆◩            
• Endgame - ◆                     • Rat's Nest - ◆                  • Starlight Service - ◆           
• Fallow Field - ◐                • Rod's Fuel - ◆                  • Sunset Mesa - ◐                 
• Gaslight - ◆◩                   • Ruin Station - ◆◩              • The Golden Riviera - ◐          
======================================================================================================

--- DEPARTURE ---
Location : 
```
4.  At the **DEPARTURE** prompt, type the first letters of your start location, then press **Enter**.
5.  At the **ARRIVAL** prompt, type your final destination, then press **Enter**.
6.  At the **WAYPOINTS** prompt, type your intermediate locations one at a time, or separate them with commas (for example: `orbit, ruin, gas`).
7.  Press **Enter** on an empty line to start the calculation.

> **⚠️Performance Note:** This script checks all possible route combinations (`O(n!)` factorial complexity). Calculations are instantaneous up to **8 or 9 waypoints**, but take much longer with 10 or more. **Recommendation:** Limit your selection to **9 waypoints maximum** per calculation, or divide long routes into two separate segments.

### Output Example
```text
================================================================
WAYPOINTS | DESTINATION                      | DISTANCE
------------------------------------------------------------
DEPARTURE | Checkmate - ◆◩                   |
#1        | Orbituary - ◆◩                   |    28.00 Gm
#2        | Ruin Station - ◆◩                |    52.00 Gm
ARRIVAL   | Stanton Gateway - ◆◩             |    82.68 Gm
------------------------------------------------------------
TOTAL : 162.68 Gm
```

---

## License
This project uses the **Unlicense** (public domain). You can copy, modify, and distribute this software without restrictions.
