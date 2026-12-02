class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_bool = False 
        for i in range(9): 
            row_count = [] #resets the list at every new ROW 
            for space in board[i]:
                if space != "." and space not in row_count:
                    row_count.append(space)
                elif space in row_count:  
                    return False 
                row_bool = True

        col_bool = False
        col_dic = {0:[] ,1:[], 2:[] ,3:[] ,4:[] ,5:[] ,6:[] ,7:[] ,8:[]}
        #check each row at the smae index 
        for i in range(9): 
            for j in range(len(board[i])): 
                if board[i][j] != "." and board[i][j] not in col_dic[j]: 
                    col_dic[j].append(board[i][j])
                elif board[i][j] in col_dic[j]: 
                    return False 
                col_bool = True 
                #you need to keep track if it is a new j and also in col_countdown 
        
        three_bool = False
        three_dic = {(i,j):[] for i in range(3) for j in range(3)}
        for i in range(9): 
            for j in range(len(board[i])): 
                if board[i][j] != "." and board[i][j] not in three_dic[i//3,j//3]: 
                    three_dic[i//3,j//3].append(board[i][j])
                elif board[i][j] in three_dic[i//3,j//3]: 
                    return False 
                three_bool = True
        return True 




        