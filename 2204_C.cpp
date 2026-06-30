#include <bits/stdc++.h>
#include <numeric>
using namespace std;

void solve() {
    unsigned long long a,b,c,m; cin >>a >>b >>c >> m;
    unsigned long long x,y,z = 0;
    unsigned long long f = std::lcm(a, b);
    unsigned long long g = std::lcm(b, c);
    unsigned long long h = std::lcm(a, c);
    unsigned long long p = std::lcm(a, g);
    unsigned long long out1 = (m/a)*6 - (m/f)*3 - (m/h)*3 + (m/p)*2;
    unsigned long long out2 = (m/b)*6 - (m/f)*3 - (m/g)*3 + (m/p)*2;
    unsigned long long out3 = (m/c)*6 - (m/g)*3 - (m/h)*3 + (m/p)*2;
    cout << out1 << " " << out2 << " " << out3 << endl;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int t;
    cin >> t;
    while (t--) solve();
    
    return 0;
}