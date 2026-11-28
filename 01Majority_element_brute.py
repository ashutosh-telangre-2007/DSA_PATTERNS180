# program to find the majority element in array using brute force

class Solution:
    def majority_ele(self,li):
        
        n = len(li)
        
        for i in range(n):
            count = 0
            for j in range(n):
                if li[i]==li[j]:
                    count+=1
            if count > n/2:
                return li[i]
        
        return -1

def main():
    
    n = int(input("Enter no. of element : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    print(f"MAJORITY ELEMENT {sol.majority_ele(li)}")

if __name__=="__main__":
    main()