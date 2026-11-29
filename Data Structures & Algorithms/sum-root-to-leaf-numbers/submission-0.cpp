class Solution {
public:
    int sumNumbers(TreeNode* root) {
        if (!root) return 0;

        int sum = 0;

        function<void(TreeNode*, int)> dfs = [&](TreeNode* node, int num) {
            if (!node) return;

            num = num * 10 + node->val;

            if (!node->left && !node->right) {
                sum += num;
                return;
            }

            dfs(node->left, num);
            dfs(node->right, num);
        };

        dfs(root, 0);
        return sum;
    }
};