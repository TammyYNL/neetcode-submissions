class Solution {
    fun isAnagram(s: String, t: String): Boolean {
        val occuranceS = IntArray(26)
        val occuranceT = IntArray(26)
        for(char in s) {
            occuranceS[char - 'a']++
        }
        for (char in t) {
            occuranceT[char - 'a']++
        }
        for (i in 0 until 26) {
            if(occuranceS[i] != occuranceT[i]) {
                return false
            }
        }
        return true
    }
}
