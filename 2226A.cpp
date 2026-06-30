#include <bits/stdc++.h>
using namespace std;

int main()
{
    int t; cin >> t;
    int MOD = 676767677;
    while(t--)
    {
        int n; cin >> n;
        vector<int> v(n);
        for(int &x : v) cin >> x;
        int cnt=0;
        long long sum = 0;
        bool b = false;
        for(int i=n-1;i>-1;i--)
        {
            if (v[i]!=1)
            {
                sum += v[i];
                sum %= MOD;
            }
        }
        if (v[n-1]==1) {
            sum += 1;
            sum %= MOD;
        }    
        cout << sum << endl;
    }
}