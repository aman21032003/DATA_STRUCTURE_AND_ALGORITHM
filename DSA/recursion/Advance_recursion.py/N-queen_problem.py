# # 1. n is length of row and column  find all posiile combination
# # such that in every column and in every row queen is placed
# #  in such manner that they not kill any other queen
# # queen can move same as queen in chess
# # place queen in column wise
# # below a valid example is given
# # [[0,0],[0,1],[ Q ],[0,3]]
# # [ [Q] ,[1,1],[1,2],[1,3]]
# # [[2,0],[2,1],[2,2],[ Q ]]
# # [[3,0],[ Q ],[3,2],[3,3]]
# ans = []
# n = int(input("enter the lentgh of problem : "))
# board = ["." * n for _ in range(n)]


# def solve(col, board, ans, n):
#     if col == n:
#         ans.append(list(board))
#         return

#     for row in range(n):
#         if issafe(row, col, board, n):
#             board[row] = board[row][:col] + "Q" + board[row][col + 1 :]
#             solve(col + 1, board, ans, n)
#             board[row] = board[row][:col] + "." + board[row][col + 1 :]
#     return ans


# def is 0=safe(row, col, board, n):
#     duprow = row
#     dupcol = col

#     while row >= 0 and col >= 0:
#         if board[row][col] == "Q":
#             return False
#         row -= 1
#         col -= 1
#     row = duprow
#     col = dupcol
#     while col >= 0:
#         if board[row][col] == "Q":
#             return False
#         col -= 1

#     row = duprow
#     col = dupcol
#     while row < n and col >= 0:
#         if board[row][col] == "Q":
#             return False
#         row += 1
#         col -= 1
#     return True


# print(solve(0, board, ans, n))
# # TC=O(n!*n)
# # SC=O(n**2)


# 2. n is length of row and column  find all posiile combination
# such that in every column and in every row queen is placed
#  in such manner that they not kill any other queen
# queen can move same as queen in chess
# place queen in column wise
# below a valid example is given
# [[0,0],[0,1],[ Q ],[0,3]]
# [ [Q] ,[1,1],[1,2],[1,3]]
# [[2,0],[2,1],[2,2],[ Q ]]
# [[3,0],[ Q ],[3,2],[3,3]]
class solution:
    def solve(self, col, board, ans, leftrow, upperdiagonal, lowerdiagonal, n):
        if col == n:
            ans.append(board[:])
            return

        for row in range(n):
            if (
                leftrow[row] == 0
                and lowerdiagonal[row + col] == 0
                and upperdiagonal[n - 1 + col - row] == 0
            ):
                board[row] = board[row][:col] + "Q" + board[row][col + 1 :]
                leftrow[row] = 1
                lowerdiagonal[row + col] = 1
                upperdiagonal[n - 1 + col - row] = 1
                self.solve(
                    col + 1, board, ans, leftrow, upperdiagonal, lowerdiagonal, n
                )
                board[row] = board[row][:col] + "." + board[row][col + 1 :]
                leftrow[row] = 0
                lowerdiagonal[row + col] = 0
                upperdiagonal[n - 1 + col - row] = 0


def solvequeen(n: int) -> list[list[str]]:
    ans = []
    board = ["." * n for _ in range(n)]
    leftrow = [0] * n
    lowerdiagonal = [0] * (2 * n - 1)
    upperdiagonal = [0] * (2 * n - 1)
    obj = solution()
    obj.solve(0, board, ans, leftrow, upperdiagonal, lowerdiagonal, n)
    return ans


n = int(input("enter the length : "))
res = solvequeen(n)
print(res)

# # TC=O(n!)
# # SC=O(n**2)
