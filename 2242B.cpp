#include <bits/stdc++.h>
using namespace std;

int main () 
{
    int t; cin >> t;
    while(t--)
    {
        int n; cin >> n;
        vector<int> v(n);
        for(int &x : v) cin >> x;
        vector<int> part1(n,0);
        vector<int> part2(n,0);
        vector<int> part2_max(n-1,0);
        for (int i=0;i<n;i++)
        {
            if (i > 0) part1[i] = part1[i-1];
            if(v[i]==1) part1[i]++;
            else if(v[i]==2) part1[i]--;
            else if(v[i]==3) part1[i]--;
        }
        for (int i=0;i<n;i++)
        {
            if (i > 0) part2[i] = part2[i-1];
            if(v[i]==1) part2[i]++;
            else if(v[i]==2) part2[i]++;
            else if(v[i]==3) part2[i]--;
        }
        part2_max[n-2] = part2[n-2];
        for (int i=n-3;i>-1;i--)
        {
            part2_max[i] = max(part2[i], part2_max[i+1]);
        }
        bool found = false;
        for (int i=0;i<=n-3;i++)
        {
            if(part1[i]>=0 && part2_max[i+1] >= part2[i]) {found = true; break;}
        }
        if(found) cout << "YES" << endl;
        else cout << "NO" << endl;
    }
    return 0;
}
