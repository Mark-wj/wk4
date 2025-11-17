# Manual Implementation
def sort_dicts_manual(dict_list, key, reverse=False):
    """
    Manually sort a list of dictionaries by a specific key.
    
    Args:
        dict_list: List of dictionaries to sort
        key: Key to sort by
        reverse: Sort in descending order if True
    
    Returns:
        Sorted list of dictionaries
    """
    return sorted(dict_list, key=lambda x: x.get(key, 0), reverse=reverse)


# AI-Suggested Implementation (Tabnine suggestion)
def sort_dicts_ai(dict_list, key, reverse=False):
    """
    Sort a list of dictionaries by a specific key using AI-optimized approach.
    """
    try:
        return sorted(dict_list, key=lambda x: x[key], reverse=reverse)
    except KeyError:
        # Fallback for missing keys
        return sorted(dict_list, key=lambda x: x.get(key, float('inf')), reverse=reverse)


# Enhanced AI-Suggested with type hints and error handling
from typing import List, Dict, Any, Optional

def sort_dicts_enhanced(
    dict_list: List[Dict[str, Any]], 
    key: str, 
    reverse: bool = False,
    default: Optional[Any] = None
) -> List[Dict[str, Any]]:
    """
    Sort dictionaries with comprehensive error handling and type safety.
    
    Args:
        dict_list: List of dictionaries to sort
        key: Key to sort by
        reverse: Sort descending if True
        default: Default value for missing keys
    
    Returns:
        Sorted list of dictionaries
    """
    if default is None:
        default = float('inf') if not reverse else float('-inf')
    
    return sorted(dict_list, key=lambda x: x.get(key, default), reverse=reverse)


# Performance Testing
import time
import random

# Generate test data
test_data = [
    {'name': f'item_{i}', 'priority': random.randint(1, 100), 'score': random.random()}
    for i in range(10000)
]

# Test manual implementation
start = time.perf_counter()
result_manual = sort_dicts_manual(test_data.copy(), 'priority')
time_manual = time.perf_counter() - start

# Test AI implementation
start = time.perf_counter()
result_ai = sort_dicts_ai(test_data.copy(), 'priority')
time_ai = time.perf_counter() - start

# Test enhanced implementation
start = time.perf_counter()
result_enhanced = sort_dicts_enhanced(test_data.copy(), 'priority')
time_enhanced = time.perf_counter() - start

print(f"Manual Implementation: {time_manual:.6f} seconds")
print(f"AI Implementation: {time_ai:.6f} seconds")
print(f"Enhanced Implementation: {time_enhanced:.6f} seconds")
print(f"\nAll results identical: {result_manual == result_ai == result_enhanced}")

# Example usage
sample_data = [
    {'name': 'Task A', 'priority': 3, 'status': 'pending'},
    {'name': 'Task B', 'priority': 1, 'status': 'completed'},
    {'name': 'Task C', 'priority': 2, 'status': 'in_progress'}
]

print("\nOriginal data:", sample_data)
print("\nSorted by priority:", sort_dicts_enhanced(sample_data, 'priority'))
print("\nSorted by priority (descending):", sort_dicts_enhanced(sample_data, 'priority', reverse=True))