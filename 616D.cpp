#include <bits/stdc++.h>
using namespace std;

int main() 
{
    int n, k; cin >> n >> k;
    vector<int> v(n);
    for (int &x : v) cin >> x;

    map<int, int> data;
    int right = 0;
    int best = 0;
    int f_left = 0, f_right = 0;

    data[v[0]] = 1;

    for (int left = 0; left < n; left++)
    {
        while (right + 1 < n && (int)data.size() < k || 
               (right + 1 < n && data.find(v[right + 1]) != data.end()))
        {
            right++;
            data[v[right]]++;
        }

        int distinct = (int)data.size();
        if (distinct <= k && (right - left + 1) > best)
        {
            best = right - left + 1;
            f_left = left;
            f_right = right;
        }

        data[v[left]]--;
        if (data[v[left]] == 0) data.erase(v[left]);
    }

    cout << f_left+1 << " " << f_right+1 << endl;
    return 0;
}