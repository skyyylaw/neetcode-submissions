class Solution {
   public:
   
    void search(int i, vector<int>& combo, int sum, vector<int>& nums, int target, vector<vector<int>>& output) {
        if (sum > target) {
            return;
        } else if (sum == target) {
            output.push_back(combo);
            return;
        }
        for (int j = i; j < nums.size(); j++) {
            sum += nums[j];
            combo.emplace_back(nums[j]);
            search(j, combo, sum, nums, target, output);
            sum -= nums[j];
            combo.pop_back();
        }
    }
    vector<vector<int>> combinationSum(vector<int>& nums, int target) {
        vector<vector<int>> output;
        vector<int> combo;
        search(0, combo, 0, nums, target, output);
        return output;
    }
};
