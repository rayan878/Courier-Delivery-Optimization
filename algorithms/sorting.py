"""Parcel prioritization using merge sort (deadline, then priority)."""
def merge_sort_parcels(parcels):
    """Return a new list ordered by earliest deadline, then highest priority."""
    if len(parcels) <= 1:
        return list(parcels)
    mid = len(parcels) // 2
    left = merge_sort_parcels(parcels[:mid])
    right = merge_sort_parcels(parcels[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        a = (left[i]["deadline"], -left[i]["priority"], left[i]["id"])
        b = (right[j]["deadline"], -right[j]["priority"], right[j]["id"])
        if a <= b:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]
