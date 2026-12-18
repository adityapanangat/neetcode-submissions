class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        rowIndexLeft = 0
        rowIndexRight = len(matrix) - 1

        while rowIndexLeft <= rowIndexRight:

            mid = (rowIndexLeft + rowIndexRight) // 2

            if matrix[mid][0] == target:
                return True
            
            elif matrix[mid][0] < target:
                rowIndexLeft = mid + 1
            
            elif matrix[mid][0] > target:
                rowIndexRight = mid - 1
        
        properRow = rowIndexLeft - 1
        rowIndexLeft = 0
        rowIndexRight = len(matrix[properRow]) - 1

        while rowIndexLeft <= rowIndexRight:

            mid = (rowIndexLeft + rowIndexRight) // 2

            if matrix[properRow][mid] == target:
                return True
            
            elif matrix[properRow][mid] < target:
                rowIndexLeft = mid + 1
            elif matrix[properRow][mid] > target:
                rowIndexRight = mid - 1
        
        return False




        