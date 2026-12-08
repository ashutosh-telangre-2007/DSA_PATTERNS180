# PROGRAM TO MERGE TWO SORTED ARRAY USING TWO POINTERS 

class Solution:
    def merge2a(self,nums1:list,nums2:list):
        
         i,j = 0,0
         merged = []
         
         while i < len(nums1) and j < len(nums2):
             
             if nums1[i] < nums2[j] :
                 merged.append(nums1[i])
                 i+=1
             else:
                 merged.append(nums2[j])
                 j+=1
        
         merged.extend(nums1[i:])
         merged.extend(nums2[j:])
         
         return merged
     
def main():
    
    arr1 = [1,3,5,7]
    arr2 = [0,2,4,6,8,9]

    sol = Solution()
    
    print(f"\nMerged array : {sol.merge2a(arr1,arr2)}")

if __name__=="__main__":
    main()