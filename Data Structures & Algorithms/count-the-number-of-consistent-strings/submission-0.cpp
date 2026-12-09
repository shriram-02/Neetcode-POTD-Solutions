class Solution {
public:
    int countConsistentStrings(string allowed, vector<string>& words) {
        vector<bool> present(26, false);

        for (char c : allowed) {
            present[c - 'a'] = true;
        }

        int count = 0;

        for (string word : words) {
            bool flag = true;

            for (char c : word) {
                if (!present[c - 'a']) {
                    flag = false;
                    break;
                }
            }

            if (flag) {
                count++;
            }
        }

        return count;
    }
};