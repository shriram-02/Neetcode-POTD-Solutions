class Solution {
public:
    long long repairCars(vector<int>& ranks, int cars) {
        long long low = 1, high = 1LL * (*min_element(ranks.begin(), ranks.end())) * cars * cars;

        while (low < high) {
            long long mid = low + (high - low) / 2;
            long long total = 0;

            for (int r : ranks) {
                total += sqrt(mid / r);
                if (total >= cars)
                    break;
            }

            if (total >= cars)
                high = mid;
            else
                low = mid + 1;
        }

        return low;
    }
};