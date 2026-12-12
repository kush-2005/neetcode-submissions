class Solution {
    isAnagram(s, t) {
        if (s.length !== t.length) {
            return false;
        }

        let countS = {};
        let countT = {};

        for (let char of s) {
            countS[char] = (countS[char] || 0) + 1;
        }

        for (let char of t) {
            countT[char] = (countT[char] || 0) + 1;
        }

        for (let char in countS) {
            if (countS[char] !== countT[char]) {
                return false;
            }
        }

        return true;
    }
}