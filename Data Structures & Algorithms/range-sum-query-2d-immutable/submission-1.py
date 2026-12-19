class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.nums = matrix
        for i in range(len(self.nums)):
            for j in range(1,len(self.nums[0])):
                self.nums[i][j]+=self.nums[i][j-1]
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        sumi = 0
        for i in range(row1,row2+1):
            if col1 == 0:
                sumi+=self.nums[i][col2]
            else:
                sumi+=(self.nums[i][col2] - self.nums[i][col1-1])
        return sumi
            
    
# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)