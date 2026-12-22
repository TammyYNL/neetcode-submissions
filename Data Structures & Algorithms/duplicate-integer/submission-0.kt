class Solution {
    fun hasDuplicate(nums: IntArray): Boolean {
        val hashset = HashSet<Int>()
        for(num in nums) {
            if(hashset.contains(num)) {
                return true
            } else {
                hashset.add(num)
            }
        }
        return false
    }
}
