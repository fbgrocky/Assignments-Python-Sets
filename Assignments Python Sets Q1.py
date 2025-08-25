
from typing import Set, Dict, List

def compare_routes(ours: Set[str], theirs: Set[str]) -> Dict[str, List[str] | bool]:
    both = ours & theirs                          # intersection
    unique_ours = ours - theirs                   # only our airline
    unshared = ours ^ theirs                      # in exactly one set (symmetric difference)
    return {
        "both": sorted(both),
        "unique_ours": sorted(unique_ours),
        "unshared_any": bool(unshared),           # True if there are any not shared
        "unshared_list": sorted(unshared),        # optional: which ones are unshared
    }

def main():
    # Example data
    our_routes = {"LAX", "JFK", "CDG", "DXB"}
    competitor_routes = {"JFK", "CDG", "LHR", "BKK"}

    result = compare_routes(our_routes, competitor_routes)

    print("Destinations both airlines fly to:")
    print(result["both"], "\n")

    print("Destinations unique to OUR airline:")
    print(result["unique_ours"], "\n")

    print("Are there any destinations that neither airline shares?")
    print(result["unshared_any"])
    # Optional detail:
    print("List of not-shared (exclusive) destinations (either side):")
    print(result["unshared_list"])

if __name__ == "__main__":
    main()
