def ft_filter(function, iterable):
    """
    filter(function or None, iterable) --> filter object

    Return an iterator yielding those items of iterable for which
    function(item) is true. If function is None, return the items
    that are true.
    """
    if function is None:
        # If no function, return items that are truthy
        return [item for item in iterable if item]
    else:
        # Apply function to each item, keep if True
        return [item for item in iterable if function(item)]
