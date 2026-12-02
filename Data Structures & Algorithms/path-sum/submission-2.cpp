class Solution {
public:
    bool hasPathSum(TreeNode* root, int targetSum) {
        if (!root) return false;

        stack<pair<TreeNode*, int>> stk;
        stk.push({root, root->val});

        while (!stk.empty()) {
            auto [curr, currSum] = stk.top();
            stk.pop();

            // Check only at leaf nodes
            if (!curr->left && !curr->right && currSum == targetSum) {
                return true;
            }

            if (curr->right) {
                stk.push({curr->right, currSum + curr->right->val});
            }
            if (curr->left) {
                stk.push({curr->left, currSum + curr->left->val});
            }
        }

        return false;
    }
};