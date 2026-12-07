import math
import itertools
import traceback
import ctypes
import os

# language_dict = {
#     "ICON_MEANING": "◐ -> Surface | ◆ -> Station spatiale | ◩ -> Loading dock",
#     "START": "DÉPART",
#     "END": "ARRIVÉE",
#     "AMBIGUOUS": "[ERREUR] Saisie ambiguë",
#     "NOT_FOUND": "[ERREUR] Lieu introuvable",
#     "SELECTION": "Sélection",
#     "STEP": "Lieu",
#     "MULTI_STEPS": "ÉTAPES",
#     "DESTINATION": "DESTINATION",
#     "DISTANCE": "DISTANCE",
#     "TOTAL": "TOTAL",
#     "HINT": "LIEUX DE PASSAGE (Entrée vide pour valider)",
#     "TRY_AGAIN": "Recommencer ?",
#     "CRASH": "[CRASH] Une erreur critique est survenue :",
#     "EXIT": "Appuyez sur Entrée pour fermer le programme...",
# }

language_dict = {
    "ICON_MEANING": "◐ -> Surface | ◆ -> Space station | ◩ -> Loading dock",
    "START": "DEPARTURE",
    "END": "ARRIVAL",
    "AMBIGUOUS": "[ERROR] Ambiguous input",
    "NOT_FOUND": "[ERROR] Location not found",
    "SELECTION": "Selection",
    "STEP": "Location",
    "MULTI_STEPS": "WAYPOINTS",
    "DESTINATION": "DESTINATION",
    "DISTANCE": "DISTANCE",
    "TOTAL": "TOTAL",
    "HINT": "WAYPOINTS (Blank submit to confirm)",
    "TRY_AGAIN": "Try again?",
    "CRASH": "[CRASH] A critical error occurred:",
    "EXIT": "Press Enter to exit the program...",
}

pyro_locations_dict = {
    "Ashland - ◐": (-3965622221.893461, -42774737330.020805, 265976.590180),
    "Bueno Ravine - ◐": (-16104019781.392450, 7587544650.780657, -55043.012121),
    "Canard View - ◐": (-48118473390.856293, 48503311205.014427, -104210.228612),
    "Chawla's Beach - ◐": (-3704202834.725277, -43071407531.141129, 189342.610523),
    "Checkmate - ◆◩": (10550863484.671803, -959299359.503702, 2571755.756648),
    "Dudley & Daughters - ◆": (-62062402883.674278, -28602577028.153858, -10764520.962047),
    "Endgame - ◆": (52140944773.969345, -44113647219.894402, 2734498.950527),
    "Fallow Field - ◐": (-3704313644.110620, -43071728311.582306, 262110.714615),
    "Gaslight - ◆◩": (-4296211488.205238, -47014546578.037971, 17666075.218870),
    "Jackson's Swap - ◐": (6056859904.668401, -8725134703.798891, -273224.848647),
    "Last Landings - ◐": (-48118047765.140869, 48503305155.670471, -7951.434754),
    "Megumi - ◆◩": (29108873984.264660, 61780158835.532448, 12706257.479343),
    "Nyx Gateway - ◆◩": (-35275902938.533424, -36052293448.741425, 5231.811273),
    "Orbituary - ◆◩": (-16104236039.342888, 7587206482.425430, 224851.093576),
    "Patch City - ◆": (14526918709.542616, -10272844456.636803, 2753405.018350),
    "Rat's Nest - ◆": (-42308388155.284317, -7276095571.882400, 18512845.947221),
    "Rod's Fuel - ◆": (41418349978.461685, -11259078248.605715, -9517934.047968),
    "Ruin Station - ◆◩": (-48117838232.509102, 48503143589.652634, -100441.229385),
    "Rustville - ◐": (-7920868603.014924, -2387347665.596297, 171785.017761),
    "Sacren's Plot - ◐": (-3703973430.714950, -43071855333.722099, 195716.179846),
    "Scarper's Turn - ◐": (-48118037051.478600, 48503290214.470848, 233.234754),
    "Seer's Canyon - ◐": (-3889610903.511387, -42688332205.253975, -119699.379535),
    "Shepherd's Rest - ◐": (-16104122890.370398, 7588219046.939068, -202689.271655),
    "Stanton Gateway - ◆◩": (34178594701.877945, 40592016062.759071, 5998.743905),
    "Starlight Service - ◆": (-14605356844.761406, 6564827390.369520, 1357943.138658),
    "Sunset Mesa - ◐": (6057708176.970610, -8724811417.020597, -272094.597297),
    "The Golden Riviera - ◐": (-16104266443.968779, 7587755523.508147, 5201.752462)
}

location_names = sorted(list(pyro_locations_dict.keys()))

def configure_terminal():
    os.system("title " + "PyroFute")
    if os.name == 'nt':
        try:
            kernel32 = ctypes.windll.kernel32
            h_out = kernel32.GetStdHandle(-11)
            class COORD(ctypes.Structure):
                _fields_ = [("X", ctypes.c_short), ("Y", ctypes.c_short)]
            kernel32.SetConsoleScreenBufferSize(h_out, COORD(160, 3000))
        except Exception:
            pass

def print_locations_list(options):
    print(language_dict["ICON_MEANING"] + "\n" + "=" * 102)
    cols = 3
    rows = math.ceil(len(options) / cols)
    for r in range(rows):
        print("".join(f"• {options[c * rows + r]:<32}" for c in range(cols) if c * rows + r < len(options)))
    print("=" * 102)

def resolve_location(query, options):
    q = query.strip().lower()
    if not q:
        return None

    for opt in options:
        if opt.lower() == q:
            return opt

    starts = [opt for opt in options if opt.lower().startswith(q)]
    if len(starts) == 1:
        return starts[0]
    if len(starts) > 1:
        print(language_dict["AMBIGUOUS"] + f" : '{query.strip()}' ({', '.join(starts)}).")
        return None

    contains = [opt for opt in options if q in opt.lower()]
    if len(contains) == 1:
        return contains[0]
    if len(contains) > 1:
        print(language_dict["AMBIGUOUS"] + f" : '{query.strip()}' ({', '.join(contains)}).")
        return None

    print(language_dict["NOT_FOUND"] + f" : '{query.strip()}'.")
    return None

def calculate_distance(p1, p2):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p1, p2)))

def input_single_location(title, options):
    print(f"\n--- {title} ---")
    while True:
        query = input(language_dict["STEP"] + " : ")
        match = resolve_location(query, options)
        if match:
            print(f"-> {match}")
            return match

def input_multi_locations(title, options):
    print(f"\n--- {title} ---")
    selected = []
    while True:
        if selected:
            print(language_dict["SELECTION"] + f" : {', '.join(selected)}")
        raw = input(language_dict["MULTI_STEPS"] + " : ").strip()
        if not raw:
            return selected
        for part in raw.split(','):
            if not part.strip():
                continue
            match = resolve_location(part, options)
            if match and match not in selected:
                selected.append(match)

def find_shortest_path(start, end, waypoints, db):
    best_dist = float('inf')
    best_route = []
    clean_wp = [w for w in waypoints if w != start and w != end]
    for perm in itertools.permutations(clean_wp):
        path = [start] + list(perm) + [end]
        dist = sum(calculate_distance(db[path[i]], db[path[i + 1]]) for i in range(len(path) - 1))
        if dist < best_dist:
            best_dist = dist
            best_route = path
    return best_route, best_dist

def main():
    configure_terminal()
    print("=" * 32 + "\n" + "PyroFute " + "=" * 55)

    while True:
        print("=" * 96)
        print_locations_list(location_names)
        start_loc = input_single_location(language_dict["START"], location_names)
        end_loc = input_single_location(language_dict["END"], location_names)
        waypoints = input_multi_locations(language_dict["HINT"], location_names)
        
        route, total_m = find_shortest_path(start_loc, end_loc, waypoints, pyro_locations_dict)
        
        print("\n" + "=" * 64)
        print(f"{language_dict["MULTI_STEPS"]:<8} | {language_dict["DESTINATION"]:<32} | {language_dict["DISTANCE"]}")
        print("-" * 60)
        for i, loc in enumerate(route):
            if i == 0:
                print(f"{language_dict["START"]:<8} | {loc:<32} |")
            else:
                leg = calculate_distance(pyro_locations_dict[route[i - 1]], pyro_locations_dict[loc]) / 1e9
                lbl = language_dict["END"] if i == len(route) - 1 else f"#{i}"
                print(f"{lbl:<9} | {loc:<32} | {leg:>8.2f} Gm")
        print("-" * 60)
        print(language_dict["TOTAL"] + f" : {total_m / 1e9:,.2f} Gm\n")
        
        if input(language_dict["TRY_AGAIN"] + "(Y/n) : ").strip().lower() == 'n':
            break

if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("\n" + "=" * 60)
        print(language_dict["CRASH"])
        print("=" * 60)
        traceback.print_exc()
        print("=" * 60)
        input("\n" + language_dict["EXIT"])
