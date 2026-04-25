### CS 22B Project - P1 Pure function and Try-Except
### Group Name: Phuong Hua, Mathew Gouyer, Sydney Cao

##### Project Assignment to Practice Try-Except Exceptions #####
## For this assignment, you will design and implement a small collection of 
# pure functions related to your team's project. 

## Requirements: Be sure that for each function that you meet the requirements  and include:
# - A clear function name
# - Includes at least one parameter
# - Include a docstring and a return statement
# - Is pure and has no side effects
# - For each function, provide at least 1 test cases (eg assert) to show that it works correctly.

from typing import Iterable, Dict, Any, Optional, Tuple, List
from statistics import mean, median

##### Function 1: A decision-making function using conditionals #####
## Write a Python function that takes input data and returns a transformed version.

def compute_value_ratio(bundle_price: float, component_prices: Iterable[float]) -> Optional[float]:
    if bundle_price is None or bundle_price < 0:
        return None

    total = 0.0
    for p in component_prices:
        if p is None:
            continue
        if p < 0:
            return None
        total += float(p)

    if total <= 0:
        return None

    return float(bundle_price) / total
    
#Tests
assert compute_value_ratio(10.0, [5.0, 5.0]) == 1.0
assert compute_value_ratio(8.0, [5.0, 5.0]) == 0.8
assert compute_value_ratio(12.0, [5.0, 5.0]) == 1.2
assert compute_value_ratio(10.0, []) is None
assert compute_value_ratio(-1.0, [5.0]) is None

##### Function 2: Re-write Exception Handling #####
## Write a Python function that uses if, elif, and/or else to classify or evaluate something.

## Convert a Value Ratio (VR) into a price audit label.
## This supports our project goal: flag whether a bundle is a good deal,
## fair, or overpriced compared to buying games individually.
def price_audit_label(value_ratio: Optional[float], tol: float = 0.02) -> str:
    if value_ratio is None or tol < 0:
        return "Aww, this is invalid :("
    if value_ratio < 1.0 - tol:
        return "Yay! this is a good deal!"
    elif value_ratio <= 1.0 + tol:
        return "Okay, this is a fair deal."
    else:
        return "Oh no! this is overpriced..."
## Tests
assert price_audit_label(0.80) == "Yay! this is a good deal!"
assert price_audit_label(1.00) == "Okay, this is a fair deal."
assert price_audit_label(1.20) == "Oh no! this is overpriced..."
assert price_audit_label(None) == "Aww, this is invalid :("

##### Function 3: A function that uses try-except #####
### Write a function that safely handles invalid input and returns a meaningful result without crashing.

def parse_price_values(values: Iterable[Any]) -> Tuple[List[float], int]:
    """parse an iterable into non-negative finite floats.

    returns (parsed_list, invalid_count). treats None as a single invalid entry.
    """
    if values is None:
        return [], 1

    items = list(values)
    parsed: List[float] = []
    # attempt to parse and validate each entry
    for v in items:
        try:
            f = float(v)
        except Exception:
            # /float -> invalid
            continue
        # reject nan, inf, negative
        if not math.isfinite(f) or f < 0:
            continue
        parsed.append(f)
    # invalid count is total minus valid
    invalid = len(items) - len(parsed)
    return parsed, invalid

## Tests
assert parse_price_values(["5", 3, 2.5]) == ([5.0, 3.0, 2.5], 0)
assert parse_price_values(["5", "bad", None, "-1"]) == ([5.0], 3)
assert parse_price_values([]) == ([], 0)
# edge cases: nan and infinities counted as invalid
import math
parsed_vals, invalid_count = parse_price_values([math.nan, math.inf, -5])
assert parsed_vals == [] and invalid_count == 3

##### Function 4: A function that works with a collection #####
### Write a function that processes a collection (list, tuple, set, or dictionary) and returns a result.

def bundle_price_stats(prices: Iterable[float]) -> Optional[Dict[str, float]]:
    """Compute simple statistics for an iterable of prices.

    Uses parse_price_values internally. Returns None if no valid prices.
    """
    # none input is treated as no data
    if prices is None:
        return None
    # reuse parsing/validation logic to normalize input values
    parsed, _ = parse_price_values(prices)
    # if parsing yielded no valid numbers, return None to indicate no stats
    if not parsed:
        return None
    # sort values to compute median, min, and max deterministically
    sorted_prices = sorted(parsed)
    # number of valid entries
    count = len(sorted_prices)
    # sum of the values (coerced to float for consistency)
    total = float(sum(sorted_prices))
    # prepare statistics dictionary with basic measures
    return {
        'count': count,
        'sum': total,
        'mean': float(mean(sorted_prices)),
        'median': float(median(sorted_prices)),
        'min': float(sorted_prices[0]),
        'max': float(sorted_prices[-1]),
    }

## Tests
assert bundle_price_stats([5, 5]) == {'count': 2, 'sum': 10.0, 'mean': 5.0, 'median': 5.0, 'min': 5.0, 'max': 5.0}
assert bundle_price_stats([0, 10])['median'] == 5.0
assert bundle_price_stats([]) is None
# single value
assert bundle_price_stats([7])['mean'] == 7.0

##### Function 5: A function of your own design #####
### Choose one additional useful function for your project.

def bundle_savings(bundle_price: float, component_prices: Iterable[float]) -> Optional[Dict[str, float]]:
    """Calculate savings when buying a bundle vs buying components individually.

    Returns None for invalid inputs or when individual total <= 0.
    """
    if bundle_price is None:
        return None
    # try to convert to float
    try:
        bp = float(bundle_price)
    except Exception:
        # bundle price couldn't be converted to a num
        return None
    # ensure the bundle price is a finite, non-negative number
    if not math.isfinite(bp) or bp < 0:
        return None
    parsed, _ = parse_price_values(component_prices)
    if not parsed:
        return None
    individual_total = float(sum(parsed))
    if individual_total <= 0:
        return None
    savings = individual_total - bp
    return {
        'individual_total': individual_total,  # sum of component prices
        'bundle_price': bp,                    # bundle price as float
        'savings': savings,                    # individual_total - bundle_price
        'savings_pct': savings / individual_total,
    }

## Tests
assert bundle_savings(8.0, [5, 5]) == {'individual_total': 10.0, 'bundle_price': 8.0, 'savings': 2.0, 'savings_pct': 0.2}
assert bundle_savings(12.0, [5, 5])['savings'] == -2.0
assert bundle_savings(10.0, []) is None
assert bundle_savings('8.0', [5,5])['savings'] == 2.0


