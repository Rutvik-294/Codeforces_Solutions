#include <bits/stdc++.h>
#include <ranges>
using namespace std;

void solve() {
    string s;
    cin >> s;
    long long x = 0;
    long long z = 0;
    bool y = false;
    bool p = false;
    for (char i : s)
    {
        if (i=='1' || i=='3') y = true;
        if (i=='4' || (i=='2' && y)) x++;
    }
    for (char i : s | std::views::reverse)
    {    
        if (i=='2') p=true;
        if (i=='4' || ((i=='1' || i=='3') && !p) ) z++;
    }
    cout << min(x,z) << endl;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int t;
    cin >> t;
    while (t--) solve();
    
    return 0;
}