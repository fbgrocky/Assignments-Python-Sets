
from typing import Iterable, Set, List

def unique_customer_ids(ids: Iterable[str]) -> Set[str]:
    
    return set(ids)

def main() -> None:

    customer_ids: List[str] = ["C001", "C002", "C003", "C002", "C001", "C004"]

    uniques = unique_customer_ids(customer_ids)

    print("Original IDs:")
    print(customer_ids, "\n")

    print("Unique customer IDs (as a set):")
    print(uniques, "\n")  # order not guaranteed (sets are unordered)

    # Optional: show a readable, sorted view (not required by the task)
    print("Unique customer IDs (sorted for readability):")
    print(sorted(uniques))

if __name__ == "__main__":
    main()
