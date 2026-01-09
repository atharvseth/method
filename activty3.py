class pair_elements:
    def twosum(self,nums,target):
        lookup = {}

        for i,num in enumerate (nums):
            if target - num in lookup:
                return (lookup[target - num],i)
            lookup[num] = i

value = int(input("enter sum for which you want to make this search:"))
print("index1=%d,index2=%d" %
      pair_elements().twosum((5,15,25,35,45,55,65,1,2,3,4,5,6,7,8,9,10),value))

