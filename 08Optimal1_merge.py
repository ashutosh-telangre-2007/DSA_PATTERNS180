# PROGRAM TO MERGE TWO ARRAYS WITHOUT USING EXTRA SPACE

class Solution:
    def merge(self,nums1:list,nums2:list):
        
        n = len(nums1)
        m = len(nums2)
        
        i = n-1
        j = 0
        
        while i>=0 and j<m:
            if nums1[i] > nums2[j]:
                nums1[i],nums2[j] = nums2[j],nums1[i]
                i-=1
                j+=1
            else:
                break
        
        nums1.sort()
        nums2.sort()
        
def main():
    
    arr1 = [1,3,5,7]
    arr2 = [0,2,4,6,8,9]
    
    sol = Solution()
    
    sol.merge(arr1,arr2)
    
    print(f"\narr1 : {arr1}")
    print(f"\narr2 : {arr2}")

if __name__=="__main__":
    main()       