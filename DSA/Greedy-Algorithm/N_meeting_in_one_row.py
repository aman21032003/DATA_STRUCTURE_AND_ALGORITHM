# Two list is given start and end this two list are timing of meeting start and end of meeting
# in a single row how many meetin can be  done find maximum meetings
# choosing of meeting order does not matter
class Meeting:
    def __init__(self, start, end, position):
        self.start = start
        self.end = end
        self.position = position


class Solution:
    def maximumMeetings(self, start, end):
        n = len(start)
        # Create Meeting objects with start, end, and position
        meets = [Meeting(start[i], end[i], i + 1) for i in range(n)]

        # Sort meetings by end time (then by start time if needed)
        meets.sort(key=lambda x: (x.end, x.start))

        lastTime = meets[0].end
        count = 1  # Select the first meeting by default

        # Iterate through the rest of the meetings
        for i in range(1, n):
            if meets[i].start > lastTime:
                count += 1
                lastTime = meets[i].end

        return count


start = [1, 3, 0, 5, 8, 5]
end = [2, 4, 6, 7, 9, 9]

obj = Solution()

print(obj.maximumMeetings(start, end))
# TC=(n)
# SC=(n)
