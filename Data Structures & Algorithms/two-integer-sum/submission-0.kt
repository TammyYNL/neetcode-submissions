class Solution {
    fun twoSum(nums: IntArray, target: Int): IntArray {
        // key: num, val: pos
        val hashMap = HashMap<Int, Int>()
        for (index in nums.indices) {
            val pair = target-nums[index]
            if(hashMap.containsKey(pair)) {
                val pairPos = hashMap[pair]!!
                return intArrayOf(pairPos, index)
            }
            hashMap[nums[index]] = index
        }

        return intArrayOf()
    }
}
