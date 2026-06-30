#include <bits/stdc++.h>
using namespace std;

const int INF = 1'000'000'007;

void solve()
{
    int n;
    cin >> n;
    vector<string> d(2);
    cin >> d[0] >> d[1];

    vector<int> dp(n + 1, INF);
    dp[0] = 0;
    for (int i = 0; i < n; i++){
        dp[i + 1] = min(dp[i + 1], dp[i] + (d[0][i] != d[1][i]));
        if (i + 1 < n){
        dp[i + 2] = min(dp[i + 2], dp[i] + (d[0][i] != d[0][i + 1]) + (d[1][i] != d[1][i + 1]));
        }
    }

    cout << dp[n] << endl;
}

int main()
{
    int t; cin >> t;
    while(t--) solve();
    return 0;
}