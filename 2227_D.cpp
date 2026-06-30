#include <bits/stdc++.h>
using namespace std;

int n ; 
vector<int> v;

int func(int left, int right)
{
    set<int> s;
    for (int i=0;i<=n;i++) s.insert(i);    
    while(left >= 0 && right < 2 * n &&v[left]==v[right])
    {
        s.erase(v[left]);
        left--;
        right++;
    }
    return *s.begin();
}

void solve()
{
    cin >> n;
    v = vector<int> (2 * n);
    for (int &x : v) cin >> x;
    int x=0, y=0;
    for(int i = 0;i<2*n;i++)
    {
        if(!v[i] && !x) x = i;
        else if (!v[i]) y = i;
    }
    cout << max({func(x, x), func(y, y), func((x+y)/2, (x+y+1)/2)}) << endl;
}


int main()
{
    int t; cin >> t;
    while(t--)
    {
        solve();
    }
}