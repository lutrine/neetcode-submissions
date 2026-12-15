class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> seen;
        // put everything into hash map
        for (int num : nums) {
            // if count of current num is more than zero
            // then we know we have a duplicate
            if (seen.count(num)) {
                return true;
            }
            // add to hash map
            seen.insert(num);
        }
        // no duplicates, return false
        return false;
    }
};
