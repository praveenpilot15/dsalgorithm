class Solution(object):
    def isArraySpecial(self, nums, queries):
        n=len(nums)
        bad=[]#it will store 0 for valid pair like odd , even and 1 for not valid pairs like even even 
        for i in range(n-1):
            if (nums[i]%2== nums[i+1]%2):
                bad.append(1)
            else:
                bad.append(0)
        #1 is not valid pair 0 is valid pair 
        prefix=[0]#prefix is used to store the told count from beginning how much is valid and not valid in next ,next index and last value is the total count of valid pairs
        for i in bad:
           prefix.append(prefix[-1]+i)
           #takes last value and adds with bad to get total count form beginning
        result=[]
        for left,right in queries:
            #we have to check with given indexs wether it's special like it should not have odd,odd ,even even then false odd even ,even odd then true
            if (prefix[right]-prefix[left]>0):
                #We subtract the bad pairs that occurred before the query, leaving only the bad pairs inside the query.
                #>0 because there can be 1 or more bad pairs from beginning and we subract the left to leave bad pairs outside the query and taken only inside the query 
                result.append(False)
            else:
                result.append(True)
        return result
             
                
        
