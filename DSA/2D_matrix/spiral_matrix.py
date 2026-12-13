mat = [
    [1, 2, 3, 4, 5, 6],
    [20, 21, 22, 23, 24, 7],
    [
        19,
        32,
        33,
        34,
        25,
        8,
    ],
    [
        18,
        31,
        36,
        35,
        26,
        9,
    ],
    [
        17,
        30,
        29,
        28,
        27,
        10,
    ],
    [16, 15, 14, 13, 12, 11],
]


def spiral(mat):
    if not mat or not mat[0]:  # if mattrix is empty
        return []
    result = []
    # initiualization
    top, left = 0, 0
    bottom, right = len(mat) - 1, len(mat[0]) - 1

    while top <= bottom and left <= right:  # final condition
        # l to r
        for i in range(left, right + 1):
            result.append(mat[top][i])
        top += 1
        # t to b
        for i in range(top, bottom + 1):
            result.append(mat[i][right])
        right -= 1
        # r to l
        if top <= bottom:
            for i in range(right, left - 1, -1):
                result.append(mat[bottom][i])
            bottom -= 1
        # b to t
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(mat[i][left])
            left += 1
    return result


print(spiral(mat))
# TC=O(r*c)
# SC=O(1)
