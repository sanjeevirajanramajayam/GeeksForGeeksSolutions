class Solution:
    def minMeetingRooms(self, start, end):
        # code here
        arr = []
        for i in range(len(start)):
            arr.append((start[i], 's'))
            arr.append((end[i], 'e'))
        
        arr.sort(key=lambda x: (x[0], x[1]))
        count = 0
        maxVal = 0
        # print(arr)
        for val, key in arr:
            if key == 's':
                count += 1 
            else:
                count -= 1
            
            maxVal = max(maxVal, count)
        
        return maxVal