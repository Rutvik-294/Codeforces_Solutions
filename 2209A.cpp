#include <bits/stdc++.h>
#include <algorithm> 
using namespace std;

int main() 
{
    int t; cin >> t;
    while (t--)
    {
        long long n, c, k; cin >> n >> c >> k;
        vector<long long> v(n);
        for (long long &x : v) cin >> x;
        sort(v.begin(), v.end());
        for (int i=0; i<n; i++)
        {
            if(v[i]<=c)
            {
                long long z = min(v[i]+k, c);
                c += z;
                if(k!=0) k -= (z-v[i]);
            }
            else break;
        }
        cout << c << endl;
    }
    return 0;
}