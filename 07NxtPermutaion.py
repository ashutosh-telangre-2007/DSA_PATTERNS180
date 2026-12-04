# program to perform find the next permutation using the optimal approach

class Solution:
    def nxt_permutaion(self,li:list):
        
        n = len(li)
        
        idx = -1 
        
        for i in range(n-2,-1,-1):
            if li[i] < li[i+1]:
                idx = i
                break
        
        if idx==-1:
            li.reverse()
            return li
        
        for j in range(n-1,idx,-1):
            if li[j] > li[idx]:
                li[j],li[idx] = li[idx],li[j]
                break
        
        li[idx+1:n] = li[idx+1:n][::-1]
        
        return li

def main():
    
    
    li = [1,2,3]
    
    sol = Solution()
    
    print(sol.nxt_permutaion(li))

if __name__=="__main__":
    main()
                
            