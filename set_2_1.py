# C01. Find contiguous threshold breaches

#Implement breach_runs(value,threshold,min_length).values is a sequences 
# of integers ordered by time; min_length is a positive integer. Return a 
# list of exclusive (start_index, end_index)
# tuples for maximal contiguos runs whose readings are strictly greater than
# the threshold and whose length is at least min_length.Indices start at 0.
# a value equal to the threhold ends a run.preserve chronological order and do
# not modify inputs. Write at least assesrtions, including a run at the end and 
# empty input: state complexity

    #values = [4,9,10,5,8,8,3,7,11,12]
    #breaches_runs(values, 7, 2) -> ``]


def breach_runs(values, threshold, min_length):
    result = []
    start = None

    for i, value in enumerate(values):

        if value > threshold:
            if start is None:
                start = i

        else:
            if start is not None:
                if i - start >= min_length:
                    result.append((start, i - 1))

                start = None


    if start is not None:
        if len(values) - start >= min_length:
            result.append((start, len(values) - 1))

    return result


values = [4, 9, 10, 5, 8, 8, 3, 7, 11, 12]

print(breach_runs(values, 7, 2))
print(breach_runs([], 5, 1))
print(breach_runs([9, 10], 7, 2))
print(breach_runs([8, 5, 9], 7, 2))
